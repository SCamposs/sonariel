# Mixed runtime: diagnosis and corrective source changes

Date: **2026-11-03**. Baseline: public v0.6.1 / main `a3e93ad`. **No release or production repair performed.** The owner explicitly excluded VM, Sandbox, desktop control and installer execution. Full installation/update acceptance is therefore **NOT TESTED**.

## Established facts

The active tree has a 0.6.1 interface and a core matching the public **0.2.0** executable. Read-only PyInstaller inspection found version 0.2.0 and no music-presets module. The existing production health endpoint also returned 0.2.0; no production core was started for inspection.

| Artifact | SHA-256 |
| --- | --- |
| Installed / public 0.2.0 core | `238507a7e65144ee6df8f486d3787682f317e2a06f991ddc13d159630b3fc64e` |
| Correct public 0.6.1 core | `ae41d0b7f29726f0f396d1f5bb4c52368bcd311e0fdfbb56b072a9995c938ddd` |
| Public 0.6.1 installer | `bc488af705c971cd05bdd401401cb606bc49952eec0903a5bb282338b2cbcbfc` |
| Public 0.2.0 installer | `db423c900dc8fc801a5b30575c30ef6a39f26d17ab9d5e26776e5e13bd7d6e2c` |

Installer hashes matched GitHub release asset digests. Comparison found **1,340 matching installed files and one differing file: runtime/sonariel-core.exe**. Seven extracted `$PLUGINSDIR` resources belong to the installer itself and are correctly absent from the app tree. The Start Menu shortcut, current-user uninstall entry, open interface and Codex MCP command all point to the same mixed tree. A second coherent 0.5.0 installation exists elsewhere.

The uninstaller/resource timestamps show installation at 23:06 on November 2. An MCP client holding the old core started at 23:05 and remained alive. The installed core retained its October timestamp.

## Competing explanations

| Hypothesis | Conclusion |
| --- | --- |
| A: core replacement failed while other files updated | **Strongly supported.** Only that old executable differs and it was in use. An isolated copy returns Windows sharing violation 32 for non-truncating write access while running; access succeeds after graceful shutdown, with unchanged bytes. Historical installer decisions/logs are unavailable; NSIS installation itself was not reproduced. |
| B: another installation was updated | Coexistence is confirmed, but does not explain this snapshot: registry/shortcut/interface/MCP paths match. Separately, the updater allowed NSIS to use a registry-selected directory; binding the running app's directory removes that ambiguity. |
| C: manual preview/deploy mixed files | No evidence establishes this as the cause. Unrecorded manual actions cannot be excluded. Matching public payload/resources and uninstaller timestamps favor partial installation. |
| D: bad public packaging | Not found: the verified public 0.6.1 payload contains the correct core and preset contracts. |
| E: MCP targets another executable | Its command points to the same mixed tree. **A separate connection defect was reproduced:** public 0.6.1 accepts a live 0.2.0 core in the same profile without checking version. The desktop also omitted a colocated-binary identity check. |

The **confirmed software defect** is acceptance of an incompatible core without identity validation. A locked executable is the best-supported reason for the historical partial replacement. The exact NSIS quiet/manual-ignore path was not reproduced and must not be stated as proven.

## Corrective implementation

- A file-only `identity --expected-version VERSION` command reports identity without Store/SQLite/server/queue/trash lifecycle. Wrong version exits nonzero.
- The desktop checks the colocated core against its compiled version before connecting. Old CLI/mismatching identity produces an explicit installation diagnostic before production operations.
- Connection/MCP startup refuses a live health endpoint with a different service/version, without replacing its registry, killing it or launching a competing core. Error output uses UTF-8.
- `build.ps1` invokes `scripts/check-runtime.py` on the actual PyInstaller executable before desktop packaging, rather than trusting source declarations alone.
- Standard NSIS pre-install hooks probe core/Python DLL write access using **OPEN_EXISTING**, never truncating/deleting or terminating processes. Busy/inaccessible files abort before copying. The post-install hook runs only file identity and aborts on mismatch/failure. Standard Tauri pages/template, appearance and uninstall logic remain.
- The updater supplies the running app's resource directory in a final unquoted `/D=` argument, preserving spaces/Unicode and avoiding redirection to another registered installation. Quiet/currentUser modes remain.

These guards are not an atomic transaction or automatic rollback. A refused post-install validation can require an authorized repair; its failure must not be described as a successful update. New desktop builds must include the matching identity-capable core.

## Validation

| Check | Result |
| --- | --- |
| Python suite | PASS: 169 tests, including five identity/mismatch/no-profile-write regressions. |
| Rust | PASS: three tests cover matching/old/failed identity and NSIS target spaces/Unicode. Formatting passes. |
| Public old/new runtime transition | PASS: old MCP created a synthetic project; public 0.6.1 preserved ID/context and exposed presets/recommendations in that isolated profile. **Runtime/profile migration, not NSIS upgrade.** |
| Incompatible server adoption | REPRODUCED using extracted public 0.2.0/0.6.1 binaries only. |
| Patched packaged connection/MCP | PASS: both refuse the old live core; its registry/project state remains unchanged and it is not killed. Correct patched MCP initializes with preset tools and no jobs. |
| Lock primitive | PASS on an isolated executable: sharing violation 32 while active; write handle allowed after shutdown; no bytes changed. |
| Packaging | PASS compile-only full unsigned Tauri/NSIS bundle and extraction/identity checks. Frontend production build passes; existing Vite chunk warning remains. No installer executed. |
| Clean install, NSIS upgrade/file replacement, quiet-update lifecycle, actual coexisting-directory installer behavior | **NOT TESTED**, explicitly excluded by the owner. Extraction/compilation is not installation acceptance. |
| Production repair / studio request | **NOT EXECUTED**. Existing processes/installations, models/profile, agent settings and pending music request preserved. |

No heavy inference, terms acceptance, RAM/model/quality/preset changes or new MCP tools. The free skill 1.0.0 archive is unchanged and remains compatible with public 0.6.1 contracts. This is not new marketplace-delivery acceptance.

## Safe repair plan — requires separate authorization

1. Identify the intended installation through its shortcut/registration; preserve the other installation.
2. Close Sonariel and its MCP clients. Finish accepted jobs/review interrupted states; do not submit the studio's pending request. Closing only the window leaves the shared core alive.
3. Verify the identified idle core/data_home and request graceful shutdown through its existing authenticated lifecycle endpoint. If queue/clients block it, stop; do not force-close processes.
4. Verify/extract the official 0.6.1 installer outside production; compare dependencies again. In the observed state, only the core executable needs replacement.
5. Back up that inactive old executable with its hash, then replace only it with the verified public core. Abort on changed hashes, locks or unexpected paths; do not change permissions.
6. Verify its installed SHA-256, then reopen production/reload MCP only after authorization. Confirm actual health/MCP versions and preset/recommendation tools before declaring the studio ready. No relinking/global MCP change is expected in this same-path case.

The local repair can use the existing public package. Preventative software changes justify proposing a **v0.6.2 hotfix**, after owner review of results and untested installer lifecycle. No version bump, tag, signing-key operation, feed change or release is performed automatically.

## Primary sources

[Tauri updater](https://v2.tauri.app/plugin/updater/) and [NSIS hooks](https://v2.tauri.app/distribute/windows-installer/) describe the supported modes/extension points. [NSIS arguments](https://nsis.sourceforge.io/Docs/Chapter3.html#installerusage) require `/D` to be last, absolute and unquoted. [NSIS File](https://nsis.sourceforge.io/Reference/File) and its [execution source](https://github.com/kichik/nsis/blob/master/Source/exehead/exec.c) show that a failed extraction can be ignored and set an error flag. The previous generated section did not validate the copied Python core. This does not prove which installer decision occurred historically.
