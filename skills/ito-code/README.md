# ito code（糸）

Making videos by rendering frontend code frame by frame. The page is a
pure function of the frame number (`t = frame / fps`), so a film is
reproducible, resumable, and auditable down to the exact frame count.

Code is thread, film is thread — hence *ito* (糸). Nickname: 场记板
(the clapperboard).

## Quick start

Requirements: Python 3.9+ (standard library only), `ffmpeg` and
`ffprobe` on PATH, and a Chromium-family browser (Chrome, Chromium or
Edge). If the browser is not auto-detected, set `ITO_BROWSER` to its
executable path. No third-party fonts or audio are bundled: the
template uses system fonts and the optional tone track is synthesized
by ffmpeg.

```sh
# 3-second determinism check first
python scripts/ito.py all --config examples/short-3s.json \
    --workdir build-short --output build-short/film.mp4
python scripts/ito.py hashes --config examples/short-3s.json --workdir build-short

# then the 30-second sample (12 fps, 960x540, 360 frames)
python scripts/ito.py all --config examples/sample-30s.json \
    --workdir build-30s --output build-30s/film.mp4
```

## How it works

- One film = one JSON config: title, beats, colours, fps, duration,
  resolution. The skeleton renders once; a new topic is a new config.
- `render` screenshots the template page once per frame number.
  Frames already on disk are skipped, so an interrupted render resumes
  by filling only the missing numbers (`--force` re-renders all,
  `--jobs N` captures in parallel; the result is identical either way).
- `compose` encodes the frame sequence with ffmpeg (H.264, yuv420p).
  Music/narration belong in this stage as separate tracks, never baked
  into the render. The sample's quiet tone is ffmpeg-synthesized;
  remove `tone_hz` from the config for a silent film.
- `verify` counts frames with ffprobe and checks fps, resolution and
  duration against the config. Frame count must equal fps × seconds.
- `hashes` prints a manifest hash of the whole frame sequence: render
  twice, compare hashes, and determinism is proven, not asserted.

## Writing your own scene

Edit `template/index.html` (or point the config at your own beats and
keep the skeleton). The contract: the picture for frame *n* depends
only on *n* and the config — no wall clock, no timers, seeded
randomness only. Break that and two runs diverge; `hashes` will catch
it.

## Acceptance

`ACCEPTANCE.md` is the short-before-long checklist used to verify this
package on a clean machine: static review, clean install, two
identical short renders, resume-after-delete, then the 30-second
sample with an exact frame count.

## Provenance

Original work, written from our own code-to-video pipeline and delivery
records. It belongs to the same family of ideas as public code-video
projects; no text or implementation was copied from them (links live in
the repository README's credits section). MIT licensed, same as the
rest of this repository.
