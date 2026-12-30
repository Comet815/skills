# ito code acceptance checklist

Short before long. Each step must pass before the next starts; a
failure gets a minimal reproduction, one fix, and a re-check of that
step only. Record the machine and OS you verified on — a pass signs
only for that environment, not for every platform.

## 0. Prerequisites

- [ ] Python 3.9+, `ffmpeg` and `ffprobe` on PATH
      (`python --version`, `ffmpeg -version`, `ffprobe -version`)
- [ ] A Chromium-family browser installed (Chrome / Chromium / Edge),
      or `ITO_BROWSER` set to its executable

## 1. Static review

- [ ] No absolute paths from the author's machine anywhere in the
      package (search for drive letters and home-directory paths)
- [ ] No bundled third-party fonts, audio or images; system fonts and
      synthesized tone only
- [ ] Template reads no wall clock and starts no timers; randomness
      is seeded

## 2. Short sample, twice (determinism)

```sh
python scripts/ito.py all --config examples/short-3s.json --workdir build-a --output build-a/film.mp4
python scripts/ito.py hashes --config examples/short-3s.json --workdir build-a
python scripts/ito.py render --config examples/short-3s.json --workdir build-b
python scripts/ito.py hashes --config examples/short-3s.json --workdir build-b
```

- [ ] `verify` prints PASS: 30 frames = 10 fps × 3 s, 640×360, 3.000 s
- [ ] The two manifest hashes are identical

## 3. Resume after interruption

```sh
# delete a few frames from build-b, then render again
python scripts/ito.py render --config examples/short-3s.json --workdir build-b
python scripts/ito.py hashes --config examples/short-3s.json --workdir build-b
```

- [ ] Only the deleted frames are re-captured (watch the counts)
- [ ] Manifest hash unchanged from step 2

## 4. The 30-second sample

```sh
python scripts/ito.py all --config examples/sample-30s.json --workdir build-30s --output build-30s/film.mp4
```

- [ ] `verify` prints PASS: 360 frames = 12 fps × 30 s, 960×540, 30.000 s
- [ ] Watch the film once at normal speed: title lands in the first
      seconds, each beat is readable, the thread grows smoothly

## Author's self-run record (separate from the acceptor's signature)

- 2026-12-29, Linux VM: short sample rendered twice from clean
  directories; manifest hashes identical
  (`780ec04b…afb8b`, 30 frames); two frames deleted and resumed —
  only those two re-captured, hash unchanged; `verify` PASS
  (30 frames, 10 fps, 640×360, 3.000 s). The 30-second sample was not
  rendered on the author's side; it is step 4 above.
