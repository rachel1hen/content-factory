# content-factory

Faceless short-form video pipeline. Light work happens locally; heavy rendering
happens on **GitHub Actions** (free unlimited minutes for public repos).

## How it works

```
Laptop (light)                    GitHub Actions (heavy)
-----------------                 -----------------------
1. Research topic   (yt-* skills) 
2. Write script + scene prompts   
   (Claude Code)                  
3. Generate images (Google Flow)  
4. Commit assets/ + manifest  --> push / workflow_dispatch
                                        |
                                        v
                              5. Kokoro TTS (local server)
                              6. Whisper small subtitles
                              7. MoneyPrinterTurbo render (mpt cli)
                              8. MP4 uploaded as workflow artifact
```

## Layout

- `tasks/<slug>/manifest.jsonl` — one JSON object per video (MoneyPrinterTurbo
  batch format). Asset URLs are relative to the manifest file.
- `tasks/<slug>/assets/` — images/clips for that video.
- `ci/config.toml` — MoneyPrinterTurbo config used in CI (no secrets).
- `ci/kokoro_server.py` — minimal OpenAI-compatible Kokoro TTS server.
- `.github/workflows/render.yml` — the render pipeline.

## Producing a video

1. Research a topic, write the script, generate 4–8 scene images with Flow.
2. Create `tasks/<slug>/`, drop images in `tasks/<slug>/assets/`, write
   `manifest.jsonl` (see `tasks/demo/manifest.jsonl` for the schema).
3. Push, then either let the `push` trigger run or dispatch manually:
   `Actions → render-shorts → Run workflow → task_file=tasks/<slug>/manifest.jsonl`
4. Download the MP4 from the run's artifacts.

## Notes

- Everything is free: Kokoro TTS, Whisper small (int8), local images, public-repo
  Actions minutes. No API keys required.
- TTS is CPU-only Kokoro in CI. For cloned voices (Chatterbox/VoxCPM), render the
  voiceover on a Colab T4 and pass it as `custom_audio_file` in the manifest.
- MoneyPrinterTurbo runs headless via `mpt cli --batch-file`; see
  https://github.com/harry0703/MoneyPrinterTurbo
