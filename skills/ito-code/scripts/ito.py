#!/usr/bin/env python3
"""ito code — render a web page frame by frame and assemble it into video.

One film = one JSON config. The page is a pure function of the frame
number (t = frame / fps), so two runs produce identical frames, an
interrupted render resumes by filling only the missing frame numbers,
and the finished film's frame count is exactly fps * duration.

Commands:
  render   capture every frame as PNG (skips frames already on disk)
  compose  encode the frame sequence to MP4 with ffmpeg
  verify   ffprobe the MP4: frame count, fps and duration vs the config
  all      render, then compose, then verify

Requirements: Python 3.9+ (standard library only), ffmpeg + ffprobe on
PATH, and a Chromium-family browser (Chrome, Chromium or Edge) for
capture. Set ITO_BROWSER to the browser executable if auto-detection
misses it. No third-party fonts or audio are bundled: the template uses
system fonts, and the optional tone track is synthesized by ffmpeg.
"""
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "template" / "index.html"
PLACEHOLDER = "/*__ITO_CONFIG__*/ null"


def load_config(path):
    cfg = json.loads(Path(path).read_text(encoding="utf-8"))
    for key in ("fps", "duration_seconds", "width", "height"):
        if key not in cfg:
            raise SystemExit(f"config missing required key: {key}")
    cfg["total_frames"] = int(round(cfg["fps"] * cfg["duration_seconds"]))
    if cfg["total_frames"] <= 0:
        raise SystemExit("config yields zero frames")
    return cfg


def find_browser():
    env = os.environ.get("ITO_BROWSER")
    if env:
        if Path(env).exists():
            return env
        raise SystemExit(f"ITO_BROWSER set but not found: {env}")
    names = ["google-chrome", "google-chrome-stable", "chromium",
             "chromium-browser", "chrome", "msedge", "microsoft-edge"]
    for name in names:
        found = shutil.which(name)
        if found:
            return found
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
        "/usr/bin/chromium", "/usr/bin/chromium-browser",
    ]
    for cand in candidates:
        if Path(cand).exists():
            return cand
    # Puppeteer's browser cache, if a previous project downloaded Chrome.
    cache = Path.home() / ".cache" / "puppeteer-browsers" / "chrome"
    if cache.is_dir():
        for exe in sorted(cache.glob("*/chrome-linux64/chrome")):
            return str(exe)
        for exe in sorted(cache.glob("*/chrome-win64/chrome.exe")):
            return str(exe)
    raise SystemExit(
        "no Chromium-family browser found; install Chrome/Chromium/Edge "
        "or set ITO_BROWSER to its executable")


def build_scene(cfg, workdir):
    """Copy the template into the workdir with the config injected."""
    html = TEMPLATE.read_text(encoding="utf-8")
    if PLACEHOLDER not in html:
        raise SystemExit("template placeholder missing; template was edited?")
    public = {k: v for k, v in cfg.items() if k != "total_frames"}
    scene = workdir / "scene.html"
    scene.write_text(html.replace(PLACEHOLDER, json.dumps(public, ensure_ascii=False)),
                     encoding="utf-8")
    return scene


def frame_path(frames_dir, n):
    return frames_dir / f"frame_{n:06d}.png"


def capture_one(browser, scene, cfg, n, out):
    url = scene.resolve().as_uri() + f"?frame={n}"
    cmd = [
        browser, "--headless=new", "--disable-gpu", "--hide-scrollbars",
        "--no-sandbox", "--disable-dev-shm-usage",
        "--force-device-scale-factor=1",
        f"--window-size={cfg['width']},{cfg['height']}",
        "--virtual-time-budget=5000",
        f"--screenshot={out}", url,
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if not out.exists() or out.stat().st_size == 0:
        # Older Chromium builds reject --headless=new; retry legacy mode.
        cmd[1] = "--headless"
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    if not out.exists() or out.stat().st_size == 0:
        raise SystemExit(
            f"capture failed for frame {n}\n{proc.stderr[-2000:]}")


def cmd_render(cfg, workdir, force=False, jobs=4):
    frames_dir = workdir / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)
    scene = build_scene(cfg, workdir)
    browser = find_browser()
    todo = [n for n in range(cfg["total_frames"])
            if force or not frame_path(frames_dir, n).exists()]
    print(f"render: {cfg['total_frames']} frames total, "
          f"{len(todo)} to capture, {cfg['total_frames'] - len(todo)} already on disk")
    # Frames are independent pure functions of their number, so capturing
    # in parallel cannot change the result; it only saves wall-clock time.
    from concurrent.futures import ThreadPoolExecutor, as_completed
    done = 0
    with ThreadPoolExecutor(max_workers=max(1, jobs)) as pool:
        futures = {pool.submit(capture_one, browser, scene, cfg, n,
                               frame_path(frames_dir, n)): n for n in todo}
        for fut in as_completed(futures):
            fut.result()  # re-raises a capture failure with its frame number
            done += 1
            if done % 25 == 0 or done == len(todo):
                print(f"  captured {done}/{len(todo)}")
    print("render: done")
    return frames_dir


def cmd_compose(cfg, workdir, output):
    frames_dir = workdir / "frames"
    missing = [n for n in range(cfg["total_frames"])
               if not frame_path(frames_dir, n).exists()]
    if missing:
        raise SystemExit(
            f"compose: {len(missing)} frames missing "
            f"(first: {missing[0]}); run render first")
    if not shutil.which("ffmpeg"):
        raise SystemExit("ffmpeg not found on PATH")
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y",
           "-framerate", str(cfg["fps"]),
           "-i", str(frames_dir / "frame_%06d.png")]
    tone = cfg.get("tone_hz")
    if tone:
        # Synthesized tone, no third-party audio. Kept quiet under any
        # narration added later; drop it by removing tone_hz from config.
        cmd += ["-f", "lavfi", "-i",
                f"sine=frequency={tone}:duration={cfg['duration_seconds']}"]
    cmd += ["-c:v", "libx264", "-pix_fmt", "yuv420p",
            "-r", str(cfg["fps"]), "-frames:v", str(cfg["total_frames"])]
    if tone:
        cmd += ["-filter:a", "volume=0.08", "-c:a", "aac", "-shortest"]
    cmd += [str(output)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise SystemExit(f"ffmpeg failed:\n{proc.stderr[-3000:]}")
    print(f"compose: wrote {output}")
    return output


def probe(path):
    if not shutil.which("ffprobe"):
        raise SystemExit("ffprobe not found on PATH")
    cmd = ["ffprobe", "-v", "error", "-select_streams", "v:0",
           "-count_frames", "-show_entries",
           "stream=nb_read_frames,r_frame_rate,width,height:format=duration",
           "-of", "json", str(path)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise SystemExit(f"ffprobe failed:\n{proc.stderr[-2000:]}")
    data = json.loads(proc.stdout)
    stream = data["streams"][0]
    num, den = stream["r_frame_rate"].split("/")
    return {
        "frames": int(stream["nb_read_frames"]),
        "fps": int(num) / int(den),
        "width": stream["width"], "height": stream["height"],
        "duration": float(data["format"]["duration"]),
    }


def cmd_verify(cfg, output):
    got = probe(output)
    want_frames = cfg["total_frames"]
    ok = (got["frames"] == want_frames
          and abs(got["fps"] - cfg["fps"]) < 0.01
          and got["width"] == cfg["width"] and got["height"] == cfg["height"]
          and abs(got["duration"] - cfg["duration_seconds"]) < 1.0 / cfg["fps"] + 0.05)
    print(f"verify: frames {got['frames']} (want {want_frames} = "
          f"{cfg['fps']}fps x {cfg['duration_seconds']}s), "
          f"fps {got['fps']}, {got['width']}x{got['height']}, "
          f"duration {got['duration']:.3f}s -> {'PASS' if ok else 'FAIL'}")
    if not ok:
        raise SystemExit(1)
    return got


def cmd_hashes(cfg, workdir):
    """Print a manifest hash of the frame sequence (determinism check)."""
    frames_dir = workdir / "frames"
    digest = hashlib.sha256()
    for n in range(cfg["total_frames"]):
        p = frame_path(frames_dir, n)
        if not p.exists():
            raise SystemExit(f"hashes: frame {n} missing")
        digest.update(hashlib.sha256(p.read_bytes()).digest())
    print(f"hashes: {cfg['total_frames']} frames, manifest sha256 {digest.hexdigest()}")


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("command", choices=["render", "compose", "verify", "hashes", "all"])
    ap.add_argument("--config", required=True, help="film config JSON")
    ap.add_argument("--workdir", default="build",
                    help="frames/scene directory (default: build)")
    ap.add_argument("--output", default="build/film.mp4",
                    help="MP4 to write/read (default: build/film.mp4)")
    ap.add_argument("--force", action="store_true",
                    help="re-capture frames even if already on disk")
    ap.add_argument("--jobs", type=int, default=4,
                    help="parallel captures (default: 4; result is identical)")
    args = ap.parse_args(argv)
    cfg = load_config(args.config)
    # Resolve to absolute paths before anything is handed to the browser:
    # Chrome does not resolve a relative --screenshot path against this
    # process's working directory on Windows (frames silently fail there).
    workdir = Path(args.workdir).resolve()
    workdir.mkdir(parents=True, exist_ok=True)
    args.output = str(Path(args.output).resolve())
    if args.command in ("render", "all"):
        cmd_render(cfg, workdir, force=args.force, jobs=args.jobs)
    if args.command in ("compose", "all"):
        cmd_compose(cfg, workdir, args.output)
    if args.command in ("verify", "all"):
        cmd_verify(cfg, args.output)
    if args.command == "hashes":
        cmd_hashes(cfg, workdir)
    return 0


if __name__ == "__main__":
    sys.exit(main())
