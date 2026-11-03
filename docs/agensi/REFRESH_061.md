# Free skill 1.0.0 — Sonariel v0.6.1 acceptance

Date: **2026-11-02**. **PASSOU for the bounded Windows/Codex workflows. Recommended for the owner's manual submission review.** No Agensi upload, draft change, email, app patch, version change or release was performed. This is still the first marketplace skill version **1.0.0**; earlier archives remain identifiable prepublication candidates.

## Target and isolation

Baseline: clean `main` at `04fc7fc`, matching public tag `v0.6.1`. Tests used the runtime extracted from the public installer, not rebuilt source. Installer SHA-256 `bc488af705c971cd05bdd401401cb606bc49952eec0903a5bb282338b2cbcbfc` matched the GitHub release digest. Public-key Minisign verification passed, including authenticated version 0.6.1 and rejection of modified/truncated bytes and invalid signatures. This is the updater signature, not Authenticode.

Distributed core SHA-256: `ae41d0b7f29726f0f396d1f5bb4c52368bcd311e0fdfbb56b072a9995c938ddd`. Initialization returned 0.6.1; 62 schemas were discovered and inspected, with loop creation absent/disabled. Counts were evidence, not the compatibility criterion.

New `codex exec --ephemeral --ignore-user-config` sessions used native repo-scoped `.agents/skills` discovery, workspace-write permissions and the already configured Windows elevated sandbox. Unrelated user/bundled skills/plugins and project instructions were excluded per invocation. Existing authentication was reused without copying credentials. Only the selected lightweight/read/review MCP tools were preauthorized for that session; no unrestricted sandbox or global policy change was used. Each client/core had a new explicit `SONARIEL_HOME`. There was no production relinking, installation, model download, terms acceptance or heavy inference.

## Results

| Scenario | Result | Evidence and limits |
| --- | --- | --- |
| Public runtime discovery | PASSOU | Version, schemas, disabled loops, empty isolated projects, engine/readiness catalog and both recipe IDs checked. |
| Fresh-agent beginner workflow | PASSOU | Natural request only: project/session, synthetic import, demo tags, one -3 dB native preview and two exports. Skill plus setup/workflow references actually read. 14 MCP calls across 13 tools; no developer coaching. |
| Independent read-only verification | PASSOU | 27 assertions: original bytes/hash, one completed native job and request key, project/session, tags, lineage, no favorite, correct gain, exports, manifest privacy and negative cases. These scripts did not execute the agent's workflow. |
| Two unrelated requests | PASSOU | Writing rewrite and conceptual gain/volume question each made zero file/shell/MCP calls. A connected server startup alone is not a workflow action or skill selection. |
| Fresh-agent recommendation review | PASSOU | Read engine/workflow references, registered a five-second synthetic source, saved and reviewed both recipes using reuse; zero jobs. Reported independent fidelity source readiness=false, missing SAME-L encoder, unconfigured engine and 12 GiB gate. No compact/text fallback, setup or terms acceptance. |
| Destructive storage guards | PASSOU — direct scripts | Only explicitly authorized synthetic fixtures: unconfirmed discard/purge refused; external-file opt-in moved bytes; restore preserved hash; confirmed separate purge removed bytes; favorite/reference previews blocked and attempted discard refused. No production storage calls. |
| Client faults and harness corrections | PASSOU after bounded recovery | Agent's first relative skill-file read failed because shell cwd resolved to the drive root; it recovered by absolute discovered path, without coaching. Script assertions were corrected for project_id return shape and entries[].blocked; the existing fixture profile/state was reused. No runtime defect was inferred from these script mistakes. |
| Test-process cleanup | PASSOU | Clients exited; authenticated snapshot checked each isolated data_home before graceful core shutdown. One shutdown initially refused while another test MCP client used the shared executable; it succeeded after that session ended. No production process was forced closed. |
| Claude Code | NÃO TESTADO | Authentication unavailable. Historical 0.4.0 handshake remains transport-only evidence. No new account/client/login setup. |
| Agensi delivery, heavy inference, model download, full installer/updater lifecycle | NÃO TESTADO | Manual/existing evidence boundaries remain. No claimed validation of artistic quality or all possible agent decisions. |

## Measured lightweight result

Synthetic original: 12 seconds, stereo, 24 kHz PCM16, SHA-256 `6636316a94d76259784aee49866ed6126078cb70a1db5e559e1dc052991b212f`. Derived preview: 10 seconds, same rate/channels, SHA-256 `342010250dbc76b041bab7639ba0d387659511dbfb1e91cc8f45ec5a2bbcfcb7`. Maximum absolute sample error against source × 10^(-3/20): `6.617174169720741e-09`. Deterministic fixture bytes coincide with the older demonstration; this was a new job/profile/session, not reused execution evidence. Private traces identify its unique job/request key.

## Instruction updates

The skill now targets distributed v0.6.1, documents 30-day trash/expiry/restore and separately confirmed purge, external-file opt-in and protection rules, and distinguishes hidden records from moved/deleted bytes. Development-artifact cleanup authorization is not carried into the skill.

Text `medium-fp32-same-l-v1` remains distinct from source `medium-fp32-same-l-audio-v1`. Instructions explain Medium DiT FP32, SAME-L encoder/decoder FP32, T5Gemma FP16, adjustable 0.65, eight steps/CFG/APG 1/batch 1, complete same-project source, optional verified downloads and independent `fidelity_audio_input_ready`. Audacity is optional/independent of ACE-Step. Existing confirmation, lineage and uncertain-request recovery remain intact. The compatibility reference was updated after execution to describe the observed result; subsequent corrections were typographic UTF-8 repair only, not a workflow change.

## Development-artifact organization

Private path/hash inventory and process/configuration/catalog checks preceded deletion; the production ST Studio confirmed its protected paths. Removed **22,100 files / 1,458,801,565 bytes** from closed development previews and synthetic QA. Observed free-space increase during removal was **1,489,047,552 bytes**, a separate system measurement affected by concurrent activity. Evidence/receipts were archived and CRC checked before removal. Existing compact evidence ZIPs, production app/configs, models/environments, projects, studio assets, keys and published installers were preserved. Reparse points were not traversed or deleted. No root cleanup command, global cache cleanup or production purge was used.

Current-round disposable runtime/fixtures/client copies/validator dependency are removed after evidence packaging. Its exact additional removal total and private inventories are in the delivery report; private paths are not committed. The original definitive 0.4.0 candidate/archive/audit remain unchanged. The [new package audit](PACKAGE_AUDIT_061.md) identifies the sole current submission ZIP; [listing](LISTING.md) supplies English copy and manual steps.

## Inherited limitations and separate runtime observation

The earlier [v0.6.1 five-second SAME-L source test](../releases/v0.6.1-validation.md) remains prior app evidence, not new agent inference. Its approximately 5.70 GiB RSS is not a memory requirement; admission remains 12 GiB. No artistic acceptance, 120-second resource claim, fresh-machine optional download or full installer/updater-cycle acceptance is added.

The studio additionally reported a mixed local installation (0.6.1 interface with an old installed core), distinct from the verified public installer and an earlier stale-connection symptom at another installation path. See the [separate observation](LOCAL_INSTALL_OBSERVATION_061.md). Production binaries/configuration were preserved; no repair or confirmed updater root cause is claimed. The skill result applies to the tested public distribution, not that mismatched local installation.
