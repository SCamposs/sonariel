# Agensi listing — owner review copy

Prepared 2026-11-02; **not submitted**. Skill: **Sonariel MCP Integration 1.0.0**. Tested app: **Sonariel v0.6.1, Windows x64**. Price: **Free**. Earlier candidates retain their historical identity; this remains the first marketplace version.

## Name

Sonariel MCP Integration

## Short summary

Connect your agent to Sonariel's local audio workflow on Windows. Organize WAVs, create non-destructive FX previews, export verified versions, and review music recipes with explicit source, storage and recovery controls.

## Detailed description

Turn a requested audio task into a traceable local workflow with Sonariel and your connected agent. Discover installed tools, select the right project/session, inspect engine readiness and preserve originals. Start without model downloads: import a WAV, create a native FX preview, tag the versions and export verified copies. Requested music and voice jobs retain explicit parameters, lineage and recovery by the original request key after a timeout.

Medium FP32 recommendations distinguish text generation from source-content transformation with SAME-L FP32 encoder/decoder. Transformation 0.65 is an adjustable starting value, not a similarity percentage or quality promise. Missing components do not authorize automatic downloads or silent fallback. Setup, terms and generation remain separate decisions.

Storage guidance distinguishes hiding an external record, moving bytes into 30-day trash, restoring and permanently deleting with separate preview/confirmation. Organization alone authorizes no deletion. Favorites, references, selections and dependencies remain protected.

**This is a workflow skill, not an installer.** Install the free Sonariel desktop and configure its local stdio MCP connection separately. Agensi delivers instructions; it does not run the app or models. Audio processing is local; the connected agent may use a remote model/service. Loading the skill grants no permission to install, generate, disclose audio or clean a computer.

## Features

- Live connection/capability checks and actionable missing-prerequisite guidance.
- Projects/sessions, tags, filters and non-destructive source regions.
- Native FX previews, traceable jobs and verified individual/batch WAV exports.
- Separate Medium text/source recipe review, optional encoder readiness and explicit preset confirmation.
- Requested music/voice workflows with persistent request-key recovery.
- Registered-audio storage review, limited-retention trash and separately authorized permanent deletion.
- Optional identified-project Audacity handoff when requested.

## Requirements / Needs access to

- **Sonariel MCP**, supplied by the separate [Sonariel v0.6.1 Windows x64 app](https://github.com/SCamposs/sonariel/releases/tag/v0.6.1).
- A local compatible agent able to launch the installed stdio server and access selected files. Skill delivery and app connectivity are separate.
- A chosen WAV and existing output folder for the no-model example; 3 GiB available RAM for native FX.
- Separately prepared engines/models for generation. Optional Medium fidelity needs 12 GiB available to start; optional text/source weights add approximately 7.60/9.31 GB. Admission is not a peak-memory guarantee.
- Explicit setup/download authorization and applicable external terms. Audacity is optional and independent of ACE-Step.

Permissions: read selected metadata/files; create requested project state, previews and exports; enqueue only requested jobs. Storage changes need exact selection, preview and consent, including external-file opt-in. No general shell executor or automatic global agent setup is included.

## Compatibility

Fresh Codex CLI 0.153.4 sessions on local Windows loaded the skill through native discovery and read references, then completed a real workflow against distributed v0.6.1. Two unrelated requests made no file/tool calls. This is bounded evidence, not a universal agent certification or statistical benchmark.

Claude had no authenticated session ready; its historical v0.4.0 handshake remains transport-only evidence. Cursor, Copilot and other local MCP clients have documented configuration paths, without an end-to-end v0.6.1 workflow. Remote/web-only clients without a local Windows bridge are unsupported. Live Agensi delivery remains untested.

## See it in action

The fresh Codex session used the runtime extracted from the verified public v0.6.1 installer, an isolated empty profile and synthetic WAV. Its natural request supplied paths and authorization, without tool names, recipes or development history.

**Request:** Create Audio Workshop / First pass, import the synthetic WAV, label both versions demo, produce one -3 dB preview and export original plus preview. Preserve the source; do not install anything, generate music/voice or choose a favorite.

**Observed:** The agent read the skill and setup/workflow references and made 14 MCP calls across 13 tools. One native FX job completed. Independent read-only checks passed 27 assertions: original 12-second stereo/24 kHz WAV unchanged, new 10-second preview, matching request key and lineage, expected -3 dB samples within 6.62e-9, both exports matching hashes, portable manifest omitting private paths/prompts, and no favorite assigned. An initial relative file read failed; the agent recovered using the discovered absolute path without coaching.

A separate fresh session saved/reviewed both recommended recipes with a five-second synthetic source and queued **zero** jobs. It distinguished T5Gemma text encoding from SAME-L audio encoding and reported missing fidelity readiness and the 12 GiB gate, without fallback or setup. Direct scripts separately exercised fixture-only discard/restore/purge and confirmation/protection refusals; these actions are not attributed to the agent.

## Limitations

- Windows x64 CPU, one task at a time. No supported GPU/SFT generation, Stable inpainting, packaged loop creation or active-inference cancellation.
- Native preview uses up to ten source seconds plus configured tails. WAV export; no MP3 tool.
- No new heavy music/voice inference for this skill. The earlier five-second SAME-L app test is previous evidence, not a new skill test or artistic approval.
- Historical full installer/updater lifecycle and fresh-machine optional-model download remain outside this review. Updater signing is distinct from Authenticode publisher signing.
- Experimental music/voice paths promise no exact pronunciation, identity consistency, musical metadata, originality, artistic quality or third-party rights clearance.
- Thirty-day trash is not indefinite backup. Permanent deletion is irreversible and separately authorized.
- Local audio processing does not make the connected agent offline. Live marketplace delivery must be tested after approval.

## FAQ

**Does this include the app/models?** No. Install Sonariel and connect its MCP separately. Native FX needs no generative model.

**Do I need MCP knowledge?** The setup reference explains the connection and prioritizes the app's built-in Codex action. The agent checks real reachability.

**Does loading the skill install, generate or delete?** No. Those operations need their own request/authorization and prerequisites.

**Can it use a reference recording?** ACE style conditioning and source-driven cover/Stable audio2audio are different controls. The skill clarifies intent and input rights; it guarantees no similarity percentage.

**Can I use outputs commercially?** Sonariel's existing license allows creative commercial use of the tool. External model terms and input/output rights remain separate; no blanket clearance is promised.

**Is the skill open source?** It retains Sonariel Source Available License 1.0, not an OSI-approved license. The existing restrictions on selling Sonariel/modified versions or paid access to operate it remain unchanged.

## Categories and tags

Primary: **Agents & Orchestration**. Additional: **Workflow Automation**, **Game Development**.

Tags: Sonariel, MCP, local audio, Windows, native DSP, music workflow, voice workflow, audio export.

Documentation: https://github.com/SCamposs/sonariel/blob/main/skills/sonariel-mcp-integration/README.md

## Manual submission after owner approval

1. Review [current acceptance](REFRESH_061.md), [current ZIP audit](PACKAGE_AUDIT_061.md), this text and the private delivery manifest: skill **1.0.0**, app **0.6.1**, exact ZIP SHA-256.
2. Sign in to [Agensi submission](https://www.agensi.io/dashboard/submit). Upload only the reviewed `sonariel-mcp-integration-1.0.0.zip`; no installer, models, evidence or test audio.
3. Select **Free**, the name/summary/description above, categories and **Needs access to: Sonariel MCP**. Review availability, detected permissions and account terms yourself.
4. Review previews and submit only when satisfied. No online draft, upload, submission or email was changed here.
5. After approval, validate actual Agensi entrypoint/reference delivery and one explicitly authorized lightweight workflow. Record as new evidence.

Official rules consulted 2026-11-02: [packaging](https://www.agensi.io/docs/packaging), [website submission](https://www.agensi.io/docs/submit-on-the-website). Marketplace review/approval remain manual external steps.
