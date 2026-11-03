# Choose an available engine

Use the live `sonariel_engines_list` response and required tool schema before preparing a request. Check `installed`, `compatible`, `tested`, `blocked_reason` and mode-specific readiness. `upstream_modes` describes upstream possibilities, not supported Sonariel operations. Do not infer readiness from the name or a completed download.

| Stable v0.6.1 engine | Tool and usable profile | Available RAM gate |
| --- | --- | --- |
| `acestep-v15-turbo` | `sonariel_generate`: CPU, DiT-only; `text2music` or explicit `cover`; 10–120 s; batch 1 | 12 GiB cold / 4 GiB with managed resident model |
| `stable-audio-3-small-music` | `sonariel_music_generate`: experimental LiteRT CPU; `text2audio` 5–60 s; explicit `audio2audio` 5–120 s only when `audio_input_ready=true` | 5 GiB |
| `stable-audio-3-medium` | Same Stable contract, separate engine choice | 6 GiB |
| `stable-audio-3-medium`, `quality_profile="fidelity"` | Optional Medium DiT FP32 / SAME-L FP32; text 5–60 s; source 5–120 s with independent `fidelity_audio_input_ready` | 12 GiB |
| `chatterbox-v3` | `sonariel_voice_generate`: exact requested text, explicit supported `language`, seed, optional authorized profile | 7.5 GiB |
| `native-fx` | `sonariel_fx_render`: ordered/layered DSP; no model | 3 GiB |
| `acestep-v15-sft` | Inventory only, blocked pending validation; do not submit | Not operational |

These are admission thresholds, not peak-memory estimates or guarantees. Do not reduce them. The ACE setup recipe additionally requires at least 23 GiB total RAM; historical process usage exceeded 14 GiB. Use current diagnostics for the actual computer. Timings on another machine are not an ETA.

## Music request preparation

For Turbo, collect prompt, seed, duration, BPM, key and meter. `time_signature` is the numerator string: use `"4"` for 4/4, not `"4/4"`; inspect the allowed enum. An instrumental direction belongs in the prompt; do not invent an `instrumental` argument. The adapter fixes the Turbo inference recipe; do not add unsupported `steps`, LM/planning/autofill, Flash Attention or device fields. `batch_size=1` is mandatory. Turbo is the baseline; use an alternative only when the user chooses it.

For Stable Audio, use `engine_id`, prompt, duration, seed, batch 1 and a supported step count (4/8/16; 8 is the previously tested recipe). CFG/APG are fixed at 1. Exact BPM/key are not controllable guarantees. `audio2audio` additionally needs a registered same-project `source_id`, its full duration, encoder/resampler readiness, and an explicit `init_noise_level` in `[0.01,1)`. This value is not a perceptual similarity percentage. Do not silently crop, switch engine or fall back to text generation.

ACE style `reference_id`, ACE cover `source_id` and Stable source `source_id` are different controls. Stable Audio does **not** accept a style-only reference. When a user asks for a similar atmosphere, explain this distinction before suggesting source transformation. Regions inherit an explicit engine and style/source role; preserve that role in later requests.

## Recommended Medium recipes

Discover `sonariel_music_recommendations_list`; inspect actual readiness and returned checkpoints. These immutable revision-1 recipes are distinct:

- `medium-fp32-same-l-v1`: `text2audio`, 5–60 s; Medium DiT FP32, SAME-L decoder FP32, T5Gemma FP16. Additional optional weights: 7,596,935,760 bytes.
- `medium-fp32-same-l-audio-v1`: `audio2audio`, 5–120 s; additionally SAME-L **encoder FP32**. Total optional FP32 weights: 9,313,455,284 bytes; encoder adds 1,716,519,524 bytes. Starting `init_noise_level=0.65` is explicitly adjustable in `[0.01,1)`, not a similarity percentage, originality guarantee or promise of quality.

Both use eight steps, CFG/APG 1, six CPU threads, batch 1, SAME-L trim 12 / maximum rung 128, raw stereo float32 WAV at 44.1 kHz. Admission remains 12 GiB available; the 2.5 GiB system-available floor and 14.5 GiB child-RSS ceiling are safeguards, not peak estimates. The prior five-second app test observed about 5.70 GiB RSS; do not extrapolate it or lower admission.

Verify **`fidelity_audio_input_ready`** independently of compact's `audio_input_ready`. A text decoder or compact encoder is insufficient. Missing encoder requires an authorized setup/link review, never fallback to compact/text or automatic downloads. `include_fidelity_audio=true` is the explicit source-encoder setup-plan/install option with `quality_profile="fidelity"`. Plans accept no terms and install nothing; installs require separate authorization/terms. Existing files are reused by size/hash; linking verifies optional files/runtime/resampler. Never relink a production environment merely to read recommendations.

Use an authorized registered same-project source and its **full** 5–120 s duration. A requested shorter input needs a separate non-destructive source region first; use its ID/duration. The worker preserves the original and checks hashes. Atmosphere-only reference requests do not authorize this content transformation. [Save/review workflow](mcp-workflow.md#recommended-music).

## Voice request preparation

Use the exact text and the schema's `language` field; `language_id` is an upstream concept, not this MCP argument. Inspect the live language enum. Preserve fictional spelling intentionally supplied by the user; do not assume phonetic/IPA/SSML control or guaranteed pronunciation. Optional `original_text` is separate from the spoken text. Review same-project voice profiles; creating a referenced profile requires authorization to use that recording. No childlike timbre, identity or language should be inferred from a project's theme.

The release declares 23 languages but earlier live evidence is limited to Portuguese/Swahili paths. Cross-utterance identity is not validated. Keep official watermark behavior; do not offer removal. Model validity and the user's aesthetic approval remain separate.

## Setup and licensing boundaries

Plan first with the applicable `setup_plan`, `stable_setup_plan` or `voice_setup_plan`; inspect returned requirements. Install only after authorization. Stable installation/linking also requires this user's explicit Stability Community and Gemma acceptance; it does not register commercial use. Existing compatible installations should use their matching `environment_link` tool instead of a reinstall. Audacity is optional and configured independently; ACE linking does not require it. Do not invent an editor path or change a production link merely to inspect capabilities.

GPU acceleration, SFT generation, Stable inpainting, active-inference cancellation and packaged loop creation are not supplied by this integration. See [v0.6.1 engine evidence and notices](https://github.com/SCamposs/sonariel/blob/v0.6.1/docs/ENGINES.md). No heavy model generation is part of this skill's acceptance demo.
