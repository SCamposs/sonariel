# Architecture

## One state, two clients

The Tauri/React desktop and MCP stdio bridge use the same lightweight core process. A per-user OS file lock prevents duplicate cores. A random local port and bearer token protect its loopback-only RPC channel. The registry and token live in the user's data directory. No service listens on `0.0.0.0`.

SQLite stores projects, sessions, references, jobs, results, lineage, favorites, selection, notes, edit registrations and operation events. A single worker claims FIFO tasks. request_key prevents duplicate submissions. A remote task ID is persisted before polling and resumed by querying after recovery; uncertain sends are marked interrupted instead of being silently repeated.

## Boundaries

- `src/`: React desktop workspace, locally bundled fonts, persistent player and read-only generation details.
- `src-tauri/`: narrow Tauri IPC bridge to the local core. Release builds ship a Python runtime via PyInstaller resources.
- `core/sonariel/store.py`: SQLite schema and settings.
- `service.py`: closed RPC tool contracts, validation, task queue and workflow.
- `engine.py`: ACE-Step API adapter and owned process lifecycle.
- `studio.py`: additive voice/music/FX RPC contracts, profiles, presets and immutable exports.
- `production.py`: verified batch WAV copies with portable metadata and native loop queue requests.
- `music_presets.py`: immutable engine-specific music settings, explicit review tokens and persistent preset-use lineage.
- `src/i18n/`: bundled EN/pt-BR catalogs, locale formatting and known diagnostic presentation; no network translation or rewriting user content.
- `local_engine.py`: registry of bounded local adapters, owned subprocess watchdog and sampled RAM telemetry.
- `voice_setup.py`, `stable_setup.py`: isolated engine-specific installers; `recipes/*_worker.py` run only inside those environments.
- `native/fx/`: pinned Rust/C++ deterministic DSP, separate from all generative runtimes.
- `environment.py`, `setup.py`, `recipes/`: read-only linking, hardware diagnostics, pinned installation and verified cache reuse.
- `audacity.py`: private allowlisted scripting operations with new-project and track identity checks.
- `__main__.py`: local authenticated server, client and MCP JSON-RPC stdio transport.

The core never imports torch. Heavy inference runs in the selected engine Python process only when a job is ready and memory checks pass. Process ownership includes creation time to avoid killing a reused PID. External engines are not adopted or terminated.

Schema 2 adds voice_profiles/fx_presets without rewriting legacy tables. Schema 3 adds an asset_trash journal after a consistent SQLite backup of schema 1/2 databases. Managed output discard moves audio into the profile-owned `tmp/trash/`. Imported audio moves only after explicit `include_external_files=true`; the compatible default still hides its record. A journal records the original path, hash and timestamp before moving, including cross-volume moves. Protected assets, dependencies, changed hashes, active queues, symlinks and occupied restore targets fail closed. Previewed and confirmed permanent deletion rechecks paths, hashes, references, favorites, selections, shared paths, dependencies and queue idleness, then unlinks individual files. Metadata remains as a non-restorable `purged` tombstone; no directory deletion is exposed. The idle worker checks expiry hourly and at startup: physically trashed audio expires after 30 days, with a 30-day grace period for pre-existing trash from first activation of this lifecycle. Legacy hide-only imports never trigger automatic source deletion. Local jobs persist `_engine`, exact parameters and parent hashes, then register WAV + receipt atomically on success. Local children exit after each job. An interrupted local job is never automatically regenerated; a still-owned child prevents concurrent work after a core restart. Simple FX retains explicit gain, layered processing uses its explicit loudness target; no AI is loaded by DSP.

The MCP client can initialize and discover tools without starting the shared core. A tool call or the desktop starts it when needed. The core stops after five minutes without activity once all attached desktop processes have exited, no request or audio stream is in flight, the queue and setup are idle, and no managed engine or unresolved remote job remains. The next MCP tool call reconnects automatically. The model has a separate unload timer. Queued work survives client restarts, and cancellation only affects jobs not yet sent to ACE-Step.

The stdio transport carries one UTF-8 JSON-RPC object per line, supports initialization, notifications, ping, tool discovery and tool calls. Generation tools return immediately with a persistent job_id.

## Phase 2 functionality (distributed in v0.4.0)

Schema 4 adds `music_presets` and `music_preset_uses`, with a consistent pre-migration SQLite backup for schemas 1–3. It preserves previous rows/settings. Databases newer than the running core remain rejected; do not open a development profile in the stable app. Conditioning assets referenced by a preset are protected from discard.

`ui_preferences` is an independent setting: locale plus an installation-origin marker. Existing databases initially retain pt-BR and their existing WebView tutorial state. Fresh profiles choose a suggested language before the tutorial. Settings changes only the language preference and mounted UI. Known core messages map to stable local catalog keys; unknown external diagnostics retain their original text and a localized recovery hint. This is a presentation layer, not a replacement public backend error protocol.

Loops use the existing single native-DSP queue and ownership/watchdog contracts. No audio model or Audacity project is involved. Batch export copies registered sources, verifies hashes, uses exclusive destination creation and never overwrites a collision. Music preset review does not enqueue work; explicit confirmed generation routes through the existing engine-specific contracts and request-key safeguards.

## Phase 2.5 functionality (distributed in v0.4.0)

`library.py` owns bounded-memory region extraction, explicit region role/engine validation, organizational tags and per-project filter preferences. Schema 5 adds `asset_tags`, `library_filters` and `region_requests` after a consistent backup of schemas 1–4. Existing generation/job ownership and queue state are unchanged. Region requests have their own idempotency ledger and reuse a verified identical selection; they do not enqueue inference or rewrite a source. Style-reference excerpts retain reference protections; source excerpts retain parent/hash/frame lineage and are validated against the intended engine when used.

Tags live in a separate mutable table, not in immutable audio metadata. Results/reference listing exposes tags additively. Combined filters require an explicit project and validate its sessions/tags; the snapshot carries the selected project's saved filters. Frontend writes are serialized, stale project selections are reset, and native workspace scroll is remembered by module/project. Larger catalogs render cards in groups of 50 without changing audio or A/B semantics.

Loop `beat_grid` is optional verified timing metadata. It validates an overlap-compensated selection and preserves the intended cycle period without changing the native algorithm or stretching audio. It does not certify musical continuity. See [the acceptance protocol](LOOP_ACCEPTANCE.md) and [Phase 2.5 validation](PHASE2_5.md).
