# Submission ZIP audit — Sonariel v0.6.1 target

Date: **2026-11-02**. Local preparation only: no Agensi submission/approval or application release. The [older 0.4.0 candidate audit](PACKAGE_AUDIT.md) and archive remain unchanged.

- Skill: **Sonariel MCP Integration 1.0.0** (first marketplace publication).
- Tested companion: **Sonariel v0.6.1, Windows x64**.
- Payload source commit: `ff865bee8f6a417ab90c7564bfdd7f6275a24f0f`; subsequent documentation-only delivery commits do not change the payload.
- Filename: `sonariel-mcp-integration-1.0.0.zip`; new private delivery directory, separate from the older same-named candidate.
- Size: **23,159 bytes**; uncompressed: **48,302 bytes**.
- SHA-256: `b3c9be7613b8961a3a6971301cc94ac2962b22d0ea22a44740f72514063733d4`.
- Exactly ten text entries, one root SKILL.md, no containing folder or nested archive.

## Exact inventory

| Entry | Bytes | SHA-256 |
| --- | ---: | --- |
| `LICENSE` | 4146 | `ec749881ed6560a1fa5ccb1add318e894145f2184af34462f30545b859872230` |
| `README.md` | 2448 | `54e49bd6b8b4abf5eced09ea609accdbfe44e51d0649187d0178dacc845d95c5` |
| `SKILL.md` | 6860 | `5514065940076c90d33e5c78984fd75ca9f4f226b8ce7300ea59be478d806dc3` |
| `references/compatibility.md` | 4316 | `df2f73c9d21585c9281afb590aa5cf9a611dd0c6aa79cb860f62fad423b1e100` |
| `references/engine-capabilities.md` | 6902 | `3c4fc7215cbde79011a0d322d6bc2aa253f7e87f55300b0564e3fa8b9643e3e4` |
| `references/mcp-workflow.md` | 9274 | `288fc4df200ef4822fb65b27d3a336bbfbbe7edf9ec495bf18b6ce55eabd3f16` |
| `references/safety-and-recovery.md` | 5945 | `e9e8c562b0ac377d192c28ca515e78acda759fe8358447c2d046b8aca14dcc52` |
| `references/setup.md` | 3925 | `adff298169d538995d6af4a402675ea0aeccd32f22748c46143875ffae650978` |
| `references/troubleshooting.md` | 4043 | `1f6a26f9973e83ae0039e25eebe503d1f4aade1cfd636c6073e45c1aca64f166` |
| `templates/codex-mcp.toml.example` | 443 | `cdbe263253a8ce643c011e89205c003db7246fbc7b869d26f1b8dbab00edc00f` |

## Completed checks

- Explicit ten-file allowlist, UTF-8 decoding, YAML frontmatter (skill 1.0.0 / app 0.6.1), TOML and client JSON examples, and official skill-creator validator passed. The native FX example validates against the distributed tool schema.
- All named Sonariel tools exist in the discovered public runtime catalog. Thirty-one internal payload links/anchors resolve. Recipe IDs, mode/readiness fields, source duration and storage confirmation schemas were checked against distributed 0.6.1, not a newer main.
- ZIP CRC, exact entry order, safe relative paths, no traversal or symlink entries, byte-for-byte source comparison and repeated fixed-order/timestamp archive reproducibility passed.
- No executable, scripts, models, environments, WAVs, database, tokens, personal absolute paths or production-project material. Defined pattern checks and manual review passed; this is not an exhaustive security proof. The broader repository hygiene scan examined 796 reachable blobs / 314 working files with zero findings; historic author email remains by prior owner choice.
- Included license bytes match the existing repository license. No software-license change. No automatic bundled-skill replacement or global agent configuration change.
- Public installer digest and public-key updater signature verified, with authenticated version and modified/truncated/invalid signature rejection. The test runtime was extracted from that installer. This is not a fresh installer/updater lifecycle or Authenticode certification.
- Fresh Codex behavior and direct-script checks are separated in the [acceptance report](REFRESH_061.md). The final compatibility metadata was updated after execution; UTF-8 punctuation repair did not alter workflow semantics. No additional heavy inference was performed.

Agensi's official [packaging](https://www.agensi.io/docs/packaging) and [submission](https://www.agensi.io/docs/submit-on-the-website) rules were rechecked on 2026-11-02. The ZIP is below the documented limits. Platform permission extraction, name availability, scanning/review and live instruction/reference delivery remain untested and manual. Source availability does not waive marketplace terms; the owner must review those separately.

The production studio reported an independent [installed-runtime mismatch](LOCAL_INSTALL_OBSERVATION_061.md). It was preserved for a separate repair and does not become a claim that the user's mixed local installation is compatible.

Review [English listing and manual steps](LISTING.md#manual-submission-after-owner-approval) and the private manifest before uploading only this ZIP. Do not upload the evidence archive or app installer.
