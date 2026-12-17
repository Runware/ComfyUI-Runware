# Changelog

## 3.1.0

### Added

- Nodes for these models:
  - FLUX 3.1 Image (`bfl:flux@3.1-image`)
  - Gemini Nano Banana 3 (`google:gemini-nano-banana@3`)
  - HappyWan (`alibaba:happywan@0`)
  - HappyWan Prime (`alibaba:happywan@prime`)
  - LTX Compositing (`lightricks:ltx@compositing`)
  - LTX Shot Edit (`lightricks:ltx@shot-edit`)
  - Nano Banana (`google:4@1`)
  - PixVerse V6 Max (`pixverse:pixverse@6-max`)
  - Recraft Background Remover (`recraft:remove-background@0`)

### Changed

- The nodes need `runware-sdk` 2.4 or later. When the API answers that a model is overloaded, the retry waits as long as the API asks.
- Existing models pick up the latest parameters, ranges and defaults. MiniMax Speech 2.8 takes `volume`, `speed`, `pitch` and `emotion` from Runware Speech.

### Removed

- Nodes for these models:
  - Gemini Omni Flash 1.1 (`google:gemini@omni-flash-1.1`), removed on December 3, 2026
- Nodes for these custom model architectures:
  - Krea 2 Raw (custom model) (`krea-2-raw-oss`)
  - Krea 2 Turbo (custom model) (`krea-2-turbo-oss`)

## 3.0.0

### Added

- Nodes for these models:
  - Gemini 3.8 Flash TTS (`google:gemini@3.8-flash-tts`)
  - HeyGen Avatar 6 (`heygen:avatar@6`)
  - HeyGen Avatar 6 Turbo (`heygen:avatar@6-turbo`)
  - HeyGen Video Translate 1.0 (`heygen:video-translate@1.0`)
  - Ideogram 4.6 (`ideogram:4.6@0`)
  - Ideogram 4.6 Precise Edit (`ideogram:4.6@precise-edit`)
  - Kling IMAGE 4.0 (`klingai:kling-image@4.0`)
  - Lyria 3 Clip (`google:lyria@3-clip`)
  - Lyria 3 Pro (`google:lyria@3-pro`)
  - MiniMax H3 Image (`minimax:h3@image`)
  - MiniMax H3 Image Highspeed (`minimax:h3@image-highspeed`)
  - P-Video-2-Pro-Lipsync (`prunaai:p-video@2-pro-lipsync`)
  - Seedance 2.5 Flash (`bytedance:seedance@2.5-flash`)
  - Seedream 5.5 (`bytedance:seedream@5.5`)
- A `safety.blockContent` toggle on every model that takes `safety`. It moderates the prompt, input images and input videos before generation, and a flagged request is rejected with no charge.

### Changed

- **Breaking:** workflows saved with 2.1.5 load 259 nodes with values in the wrong widgets, because new widgets move the ones after them, `safety.blockContent` on most of them. After updating, open each saved workflow and check the values of its Runware nodes.
- Llama 3.1 8B Prompt Enhancer is now `runware:llama-3.1-8b@prompt-enhancer` (was `runware:llama-3-1-8b@prompt-enhancer`).
- The nodes need `runware-sdk` 2.1 or later. A request that timed out is no longer sent again when that could run and bill it twice, and a request the API turns down shows the API's own error.
- Existing models pick up the latest parameters, ranges and defaults. Topaz Wonder 4 takes a width and height in place of an upscale factor.

### Removed

- Nodes for these models:
  - Gemma 4 31B (`google:gemma@4-31b`), now served only on the OpenAI-compatible endpoints
  - GPT Image 1 Mini (`openai:1@2`), deactivated on December 1, 2026
  - GPT Image 1.5 (`openai:4@1`), deactivated on December 1, 2026
  - ImagineArt 1.5 (`imagineart:1@5`)
  - ImagineArt 1.5 Pro (`imagineart:1.5-pro@0`)
  - ImagineArt 2.0 (`imagineart:2.0@0`)
  - MiniMax M2.7 (`minimax:m2.7@0`), removed on November 18, 2026
  - MiniMax M2.7 Highspeed (`minimax:m2.7@highspeed`), removed on November 18, 2026
  - Seedance 1.5 Pro (`bytedance:seedance@1.5-pro`), deactivated on November 11, 2026

## Earlier versions

Releases before 3.0.0 have no entry here. Their notes are on the GitHub releases.
