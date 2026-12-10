#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

use serde_json::{json, Value};
use std::{process::Command, sync::Mutex};
use tauri::Manager;
mod updates;

#[derive(Default)]
struct Core {
    connection: Mutex<Option<Value>>,
}

fn core_command(app: &tauri::AppHandle, mode: &str) -> Result<Command, String> {
    let mut command;
    if cfg!(debug_assertions) {
        let root = std::path::Path::new(env!("CARGO_MANIFEST_DIR"))
            .parent()
            .unwrap();
        command = Command::new(root.join(".venv/Scripts/python.exe"));
        command.args(["-m", "sonariel", mode]).current_dir(root);
    } else {
        let resource = app.path().resource_dir().map_err(|e| e.to_string())?;
        command = Command::new(resource.join("runtime/sonariel-core.exe"));
        command.arg(mode);
    }
    #[cfg(windows)]
    {
        use std::os::windows::process::CommandExt;
        command.creation_flags(0x08000000);
    }
    Ok(command)
}

fn validate_core_identity(bytes: &[u8], success: bool, expected: &str) -> Result<(), String> {
    let identity: Value = serde_json::from_slice(bytes).unwrap_or(Value::Null);
    if !success || identity["service"] != "Sonariel" || identity["version"] != expected {
        return Err(format!(
            "Instalação inconsistente: a interface requer o núcleo Sonariel {expected}. \
             O executável instalado não confirmou essa versão. Feche o aplicativo e as \
             conexões MCP e revise a instalação antes de continuar. Nenhum dado foi alterado."
        ));
    }
    Ok(())
}

fn connect(app: &tauri::AppHandle, state: &Core) -> Result<Value, String> {
    let mut cached = state.connection.lock().map_err(|e| e.to_string())?;
    if let Some(value) = cached.as_ref() {
        return Ok(value.clone());
    }
    // A file-only command: never opens the profile or starts a core to identify it.
    let identity = core_command(app, "identity")?
        .args(["--expected-version", env!("CARGO_PKG_VERSION")])
        .output()
        .map_err(|e| format!("Não foi possível verificar o núcleo instalado: {e}"))?;
    validate_core_identity(
        &identity.stdout,
        identity.status.success(),
        env!("CARGO_PKG_VERSION"),
    )?;
    let output = core_command(app, "connection")?
        .args(["--desktop-pid", &std::process::id().to_string()])
        .output()
        .map_err(|e| e.to_string())?;
    if !output.status.success() {
        return Err(String::from_utf8_lossy(&output.stderr).to_string());
    }
    let value: Value = serde_json::from_slice(&output.stdout).map_err(|e| e.to_string())?;
    *cached = Some(value.clone());
    Ok(value)
}

#[cfg(test)]
mod identity_tests {
    use super::validate_core_identity;

    #[test]
    fn matching_core_is_accepted() {
        assert!(validate_core_identity(
            br#"{"service":"Sonariel","version":"0.6.1"}"#,
            true,
            "0.6.1"
        )
        .is_ok());
    }

    #[test]
    fn old_missing_or_failed_identity_is_rejected() {
        for (bytes, success) in [
            (&br#"{"service":"Sonariel","version":"0.2.0"}"#[..], true),
            (&br#"{"service":"Other","version":"0.6.1"}"#[..], true),
            (&b"old CLI usage"[..], false),
            (&br#"{"service":"Sonariel","version":"0.6.1"}"#[..], false),
        ] {
            assert!(validate_core_identity(bytes, success, "0.6.1").is_err());
        }
    }
}

#[tauri::command]
async fn rpc(
    app: tauri::AppHandle,
    state: tauri::State<'_, Core>,
    method: String,
    args: Value,
) -> Result<Value, String> {
    if app
        .state::<updates::Updates>()
        .installing
        .load(std::sync::atomic::Ordering::SeqCst)
    {
        return Err("Atualização em andamento. Aguarde o reinício.".into());
    }
    let info = connect(&app, &state)?;
    if method == "__connection" {
        return Ok(info);
    }
    let url = format!("{}/rpc", info["url"].as_str().ok_or("Missing URL")?);
    let token = info["token"].as_str().ok_or("Missing token")?.to_string();
    let args = if method == "codex_register" && !cfg!(debug_assertions) {
        let executable = app
            .path()
            .resource_dir()
            .map_err(|e| e.to_string())?
            .join("runtime/sonariel-core.exe");
        json!({"executable": executable.to_string_lossy()})
    } else {
        args
    };
    tauri::async_runtime::spawn_blocking(move || {
        let client = reqwest::blocking::Client::builder()
            .timeout(std::time::Duration::from_secs(300))
            .build()
            .map_err(|e| e.to_string())?;
        let response: Value = client
            .post(url)
            .bearer_auth(token)
            .json(&json!({"method":method,"args":args}))
            .send()
            .map_err(|e| e.to_string())?
            .json()
            .map_err(|e| e.to_string())?;
        if let Some(error) = response.get("error") {
            return Err(error.as_str().unwrap_or("Core error").to_string());
        }
        Ok(response["result"].clone())
    })
    .await
    .map_err(|e| e.to_string())?
}

fn main() {
    tauri::Builder::default()
        .plugin(tauri_plugin_dialog::init())
        .plugin(tauri_plugin_updater::Builder::new().build())
        .manage(Core::default())
        .manage(updates::Updates::default())
        .invoke_handler(tauri::generate_handler![
            rpc,
            updates::updates_check,
            updates::updates_install
        ])
        .run(tauri::generate_context!())
        .expect("Unable to start Sonariel");
}
