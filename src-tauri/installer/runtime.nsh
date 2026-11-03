; Fail before replacing files when the existing core cannot be opened for write.
; OPEN_EXISTING never truncates/deletes. No process is terminated by these hooks.
!macro SonarielRequireWritable FILE LABEL
  IfFileExists "${FILE}" 0 ${LABEL}_done
    Push $0
    System::Call 'kernel32::CreateFileW(w "${FILE}", i 0x40000000, i 7, p 0, i 3, i 0, p 0) p .r0'
    ${If} $0 == -1
      Pop $0
      SetErrorLevel 2
      MessageBox MB_OK|MB_ICONSTOP "Sonariel: runtime em uso ou sem acesso. Feche o aplicativo e as conexoes MCP antes de instalar. Runtime is busy or inaccessible; close Sonariel and its MCP clients. No process was stopped." /SD IDOK
      Abort
    ${EndIf}
    System::Call 'kernel32::CloseHandle(p r0)'
    Pop $0
  ${LABEL}_done:
!macroend

!macro NSIS_HOOK_PREINSTALL
  !insertmacro SonarielRequireWritable "$INSTDIR\runtime\sonariel-core.exe" sonariel_core
  !insertmacro SonarielRequireWritable "$INSTDIR\runtime\_internal\python312.dll" sonariel_python
!macroend

!macro NSIS_HOOK_POSTINSTALL
  Push $0
  Push $1
  ; File-only identity: must never start a server or open a production database.
  nsExec::ExecToStack /TIMEOUT=30000 '"$INSTDIR\runtime\sonariel-core.exe" identity --expected-version "${VERSION}"'
  Pop $0
  Pop $1
  ${If} $0 != "0"
    Pop $1
    Pop $0
    SetErrorLevel 3
    MessageBox MB_OK|MB_ICONSTOP "Sonariel: nucleo instalado nao corresponde a interface. A instalacao nao foi validada; nao inicie a producao. Installed runtime validation failed; review this installation before use." /SD IDOK
    Abort
  ${EndIf}
  Pop $1
  Pop $0
!macroend
