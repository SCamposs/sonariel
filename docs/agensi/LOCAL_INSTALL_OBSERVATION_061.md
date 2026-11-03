# Separate installed-runtime mismatch observation

Date: 2026-11-02. **Follow-up app investigation, not repaired in the skill/cleanup task.** The skill's public-distribution acceptance remains separate from the user's installed copy.

The production studio reported an interface identifying as 0.6.1 while its colocated installed core's embedded Python package identified as 0.2.0. The current core process health response also identified as 0.2.0, and `music_presets_list` returned an unsupported-operation error. A private read-only PyInstaller inspection found the older service and no `sonariel.music_presets` module. No generation had been submitted by that attempted preset workflow.

Reported installed core SHA-256: `238507a7e65144ee6df8f486d3787682f317e2a06f991ddc13d159630b3fc64e`. The correctly extracted and tested public v0.6.1 core has SHA-256 `ae41d0b7f29726f0f396d1f5bb4c52368bcd311e0fdfbb56b072a9995c938ddd`. Consequently an old process alone does not explain the report: the installed core file itself differs. The verified public installer contains the new runtime; whether the local mismatch arose from update replacement, installation location or another cause remains unproven.

Earlier in this chat, a different installed location reported a stale cached loopback RPC connection; reopening restored its connectivity and returned 0.5.0. Do not collapse these observations into one proven root cause or claim a reconnection fix repairs the mixed installed files.

Keep both installations and the production profile intact pending a separate authorized repair. Do not relink engines, patch the database, replace binaries, change MCP registration or terminate production clients as part of skill acceptance/cleanup. A future repair should first identify the launch/registration paths and idle queue, then validate runtime identity and preset tools after the chosen installation is repaired. Private filesystem/process evidence stays outside Git.
