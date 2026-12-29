"""Render the animation from its arranged layers. Frame numbers start at zero."""
import argparse
import hashlib
import importlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "renderer"
FPS = 60
LENGTH = 12_852
ACTIVE = None
for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
            "NUMEXPR_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ[key] = "1"


def shots():
    """Contiguous half-open exposure ranges with a fixed order of layers."""
    rows = json.loads((DATA / "shots.json").read_text(encoding="utf-8"))
    cursor = 0
    for i, row in enumerate(rows):
        if row["start"] != cursor or not cursor < row["stop"] <= LENGTH:
            raise ValueError(f"Gap or overlap in shots.json at row {i + 1}")
        if not re.fullmatch(r"[a-zA-Z_]\w*(?:\+[a-zA-Z_]\w*)*", row["layers"]):
            raise ValueError(f"Invalid layer list at row {i + 1}")
        cursor = row["stop"]
    if cursor != LENGTH:
        raise ValueError(f"Expected {LENGTH} frames, found {cursor}")
    return rows


def camera(width, layers, smooth=True):
    """Install exactly one layer stack per process, as in the original render."""
    global ACTIVE
    if ACTIVE is not None and ACTIVE != layers:
        raise RuntimeError("A different layer stack needs its own worker process.")
    if ACTIVE is None:
        sys.path[:0] = [str(DATA / "lagoon26"), str(DATA / "snapshots" / "r24m"),
                        str(DATA / "gleam25")]
        import cv2
        cv2.setNumThreads(1)
        # Registration order matters. Several transitions wrap existing drawings.
        import cut
        import a_morning, b_street, c_chorus, d_roll
        import e_days, f_moon, g_dream, h_sail
        import voyage
        voyage.register()
        import i_close, j_last
        import shutter
        ACTIVE = layers
        for key in layers.split("+"):
            if key and key != "base":
                importlib.import_module(key).install()
    from shutter import Exposure
    return Exposure(width, smooth=smooth)


def sha256(path):
    with path.open("rb") as buf:
        return hashlib.file_digest(buf, "sha256").hexdigest()


def check(rows):
    """Check the production assets without importing the graphics libraries."""
    modules = {p.stem for p in DATA.rglob("*.py")}
    required = {m for row in rows for m in row["layers"].split("+")} - {"base"}
    missing = sorted(required - modules)
    if missing:
        raise ValueError(f"Missing layers: {', '.join(missing)}")
    entries = (ROOT / "assets.sha256").read_text(encoding="utf-8").splitlines()
    broken = []
    for line in entries:
        expected, filename = line.split("  ", 1)
        path = ROOT / filename
        if (not path.resolve().is_relative_to(ROOT) or not path.is_file()
                or sha256(path) != expected):
            broken.append(filename)
    if broken:
        raise ValueError("Check these project assets:\n" + "\n".join(broken))
    print(f"{len(rows)} exposure ranges, {LENGTH} frames, "
          f"{len(entries)} verified assets.")


def frame(n, width, draft, rows, target):
    from PIL import Image
    row = next(r for r in rows if r["start"] <= n < r["stop"])
    exposure = camera(width, row["layers"], smooth=not draft)
    pic = Image.fromarray(exposure.picture(n)).convert("RGB")
    with target.open("xb") as file:
        pic.save(file, "PNG")


def ffmpeg():
    import imageio_ffmpeg
    return [imageio_ffmpeg.get_ffmpeg_exe(), "-nostdin", "-v", "error", "-n"]


def expose(index, first, stop, width, draft, dest):
    """Run in a fresh interpreter. Stream RGBA directly to an H.264 encoder."""
    row = shots()[index]
    if not row["start"] <= first < stop <= row["stop"]:
        raise ValueError("Requested frames fall outside the layer stack")
    source = width if draft or width < 1920 else 3840
    cam = camera(source, row["layers"], smooth=not draft)
    scale = (f"scale={width}:{width * 9 // 16}:flags=lanczos+accurate_rnd+full_chroma_int"
             ":out_color_matrix=bt709:out_range=tv,format=yuv420p")
    uhd = width > 1920
    quality = "18" if draft else ("11.5" if uhd else "12.5")
    command = ffmpeg() + [
        "-f", "rawvideo", "-pix_fmt", "rgba", "-video_size", f"{source}x{source * 9 // 16}",
        "-framerate", str(FPS), "-i", "pipe:0", "-filter_threads", "1", "-an",
        "-vf", scale, "-c:v", "libx264", "-crf", quality,
        "-preset", "veryfast" if draft else "slow", "-threads", "4" if uhd else "2",
        "-tune", "animation", "-profile:v", "high", "-level:v", "5.2" if uhd else "4.2",
        "-maxrate", "122M" if uhd else "38M", "-bufsize", "144M" if uhd else "48M",
        "-x264-params", "ref=4:bframes=4:keyint=120:min-keyint=1:scenecut=34:aq-mode=3:"
                        "aq-strength=0.75:colorprim=bt709:transfer=bt709:colormatrix=bt709",
        "-colorspace", "bt709", "-color_trc", "bt709", "-color_primaries", "bt709",
        "-color_range", "tv", "-video_track_timescale", "60000", str(dest)]
    with subprocess.Popen(command, stdin=subprocess.PIPE, bufsize=8388608) as encoder:
        try:
            for n in range(first, stop):
                encoder.stdin.write(cam.picture(n).data)
            encoder.stdin.close()
        except BaseException:
            encoder.kill()
            try:
                encoder.stdin.close()
            except BrokenPipeError:
                pass  # Keep the original drawing exception visible.
            raise
        if encoder.wait():
            raise RuntimeError(f"Video encoding failed at frames {first}–{stop - 1}")


def chapters():
    return json.loads((DATA / "chapters.json").read_text(encoding="utf-8"))


def metadata(start, stop):
    first_ms = round(start * 1000 / FPS)
    last_ms = round(stop * 1000 / FPS)
    lines = [";FFMETADATA1", "title=小美满 · 第七张照片"]
    times = chapters()
    for i, item in enumerate(times):
        begin = round(item["t"] * 1000)
        end = round(times[i + 1]["t"] * 1000) if i + 1 < len(times) else last_ms
        begin = max(begin, first_ms)
        end = min(end, last_ms)
        if begin < end:
            lines.extend(["[CHAPTER]", "TIMEBASE=1/1000", f"START={begin - first_ms}",
                          f"END={end - first_ms}", "title=" + item["title"]])
    return "\n".join(lines) + "\n"


def concatenate(parts, first, stop, audio, target, tmp):
    # The file names are numeric and relative to this private temporary folder.
    # FFmpeg reads ffconcat durations in whole microseconds. Subtract rounded
    # boundaries so the 1/3 microsecond fractions cancel over all 485 cuts.
    def boundary(frame_number):
        return round((frame_number - first) * 1_000_000 / FPS)

    order = tmp / "parts.ffconcat"
    order.write_text("ffconcat version 1.0\n" + "".join(
        f"file '{path.name}'\nduration {(boundary(b) - boundary(a)) / 1_000_000:.6f}\n"
        for a, b, path in parts), encoding="ascii", newline="\n")
    meta = tmp / "chapters.txt"
    meta.write_text(metadata(first, stop), encoding="utf-8", newline="\n")
    args = ffmpeg() + ["-f", "concat", "-safe", "1", "-i", str(order),
                       "-f", "ffmetadata", "-i", str(meta)]
    if audio:
        args.extend(["-i", str(audio)])
    args.extend(["-map", "0:v:0", "-map_metadata", "1", "-map_chapters", "1",
                 "-c:v", "copy", "-video_track_timescale", "60000"])
    if audio:
        # The source is a 48 kHz stereo timeline. Each frame spans 800 samples.
        trim = f"atrim=start_sample={first * 800}"
        if stop < LENGTH:
            trim += f":end_sample={stop * 800}"
        args.extend(["-map", "2:a:0", "-af", trim + ",asetpts=PTS-STARTPTS",
                     "-c:a", "aac", "-b:a", "320k", "-ar", "48000"])
    args.extend(["-movflags", "+faststart", str(target)])
    subprocess.run(args, check=True)


def cache_folder(width, draft):
    """Scope reusable video parts to this exact drawing library and environment."""
    from importlib.metadata import version

    key = hashlib.sha256()
    key.update(f"{width} {draft} {sys.version} {sys.platform}".encode())
    key.update(os.environ.get("XMM_GL_BACKEND", "").encode())
    for package in ("numpy", "Pillow", "skia-python", "opencv-python-headless", "scipy",
                    "imageio-ffmpeg", "moderngl", "glcontext", "contourpy"):
        key.update(version(package).encode())
    for path in [Path(__file__).resolve(), *sorted(DATA.rglob("*"))]:
        if not path.is_file() or "__pycache__" in path.parts or path.suffix == ".md":
            continue
        key.update(path.relative_to(ROOT).as_posix().encode())
        key.update(sha256(path).encode())
    folder = ROOT / "build" / "video-parts" / key.hexdigest()[:32]
    folder.mkdir(parents=True, exist_ok=True)
    return folder


def obtain_part(command, dest, cache, first, last):
    """Restore a verified part, or save it only after its encoder exits cleanly."""
    if cache is None:
        subprocess.run(command, check=True)
        return False
    clip = cache / f"{first:05d}-{last:05d}.mp4"
    stamp = clip.with_suffix(".sha256")
    if stamp.is_file() and clip.is_file() and sha256(clip) == stamp.read_text("ascii").strip():
        shutil.copyfile(clip, dest)
        return True
    subprocess.run(command, check=True)
    with tempfile.TemporaryDirectory(dir=cache) as temp:
        path = Path(temp) / clip.name
        digest = path.with_suffix(".sha256")
        shutil.copyfile(dest, path)
        digest.write_text(sha256(path) + "\n", encoding="ascii")
        path.replace(clip)
        digest.replace(stamp)
    return False


def movie(args, rows, target):
    if args.audio:
        import soundfile as sf
        args.audio = args.audio.resolve(strict=True)
        info = sf.info(args.audio)
        if info.samplerate != 48000 or info.channels != 2 or info.frames < args.stop * 800:
            raise ValueError("Use a 48 kHz stereo mix covering the requested timeline.")
    cache = cache_folder(args.width, args.draft) if args.resume else None
    with tempfile.TemporaryDirectory(prefix=".expose-", dir=target.parent) as folder:
        tmp = Path(folder)
        parts = []
        with ThreadPoolExecutor(max_workers=args.jobs) as pool:
            tasks = {}
            for i, row in enumerate(rows):
                first, last = max(row["start"], args.start), min(row["stop"], args.stop)
                if last <= first:
                    continue
                dest = tmp / f"{i:04d}.mp4"
                parts.append((first, last, dest))
                command = [sys.executable, "-B", str(Path(__file__).resolve()), "_expose",
                           str(i), str(first), str(last), str(args.width), str(int(args.draft)),
                           str(dest)]
                task = pool.submit(obtain_part, command, dest, cache, first, last)
                tasks[task] = (first, last, row["name"])
            try:
                for count, done in enumerate(as_completed(tasks), 1):
                    restored = done.result()
                    start, end, name = tasks[done]
                    if restored:
                        name += " (cached)"
                    print(f"{count:3d}/{len(parts)}  [{start}, {end})  {name}", flush=True)
            except BaseException:
                for task in tasks:
                    task.cancel()
                raise
        concatenate(parts, args.start, args.stop, args.audio, target, tmp)


def main():
    if sys.argv[1:2] == ["_expose"]:
        index, begin, end, width, draft = map(int, sys.argv[2:7])
        expose(index, begin, end, width, bool(draft), Path(sys.argv[7]))
        return

    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument("--check", action="store_true", help="Check assets and layer names")
    action.add_argument("--chapters", action="store_true", help="Show chapter timings")
    action.add_argument("--locate", type=int, metavar="N", help="Print the layers at frame N")
    action.add_argument("--frame", type=int, metavar="N", help="Render a single PNG")
    action.add_argument("--movie", action="store_true", help="Encode an MP4")
    parser.add_argument("--width", type=int, default=1920, help="Output width, multiple of 32")
    parser.add_argument("--draft", action="store_true", help="Single sample, faster encoding")
    parser.add_argument("--start", type=int, default=0, help="First frame of the movie")
    parser.add_argument("--stop", type=int, default=LENGTH, help="Exclusive final frame")
    parser.add_argument("--resume", action="store_true", help="Cache finished video parts under build/")
    parser.add_argument("--audio", type=Path, help="Full 48 kHz stereo mix starting at frame 0")
    parser.add_argument("--jobs", type=int, default=2, help="Concurrent render processes")
    parser.add_argument("--out", type=Path, help="New .png or .mp4 file")
    args = parser.parse_args()
    rows = shots()
    if args.check:
        return check(rows)
    if args.chapters:
        for item in chapters():
            t = item["t"]
            print(f"{int(t // 60):02}:{t % 60:06.3f}   {round(t * FPS):5}   {item['title']}")
        return
    for n in (args.frame, args.locate):
        if n is not None and not 0 <= n < LENGTH:
            parser.error(f"Frame number must be 0–{LENGTH - 1}")
    if args.locate is not None:
        row = next(r for r in rows if r["start"] <= args.locate < r["stop"])
        print(f"{row['name']}  [{row['start']}, {row['stop']})")
        modules = {p.stem: p for p in DATA.rglob("*.py")}
        for layer in row["layers"].split("+"):
            if layer != "base":
                print(modules[layer].relative_to(ROOT).as_posix())
        return
    if not 320 <= args.width <= 3840 or args.width % 32:
        parser.error("Choose a multiple of 32 between 320 and 3840")
    if not 0 <= args.start < args.stop <= LENGTH or args.jobs < 1:
        parser.error(f"Use 0 <= start < stop <= {LENGTH} and at least one job")
    if not args.movie and (args.audio or args.resume or args.start != 0 or args.stop != LENGTH):
        parser.error("--start, --stop, --audio and --resume apply to --movie only")
    name = "film.mp4" if args.movie else f"frame-{args.frame:05d}.png"
    target = (args.out if args.out else ROOT / "build" / name).resolve()
    if target.exists() or target.suffix.lower() != Path(name).suffix:
        parser.error(f"Choose a new {Path(name).suffix} path. Cannot write {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    if args.movie:
        movie(args, rows, target)
    else:
        frame(args.frame, args.width, args.draft, rows, target)
    print(target)


if __name__ == "__main__":
    main()
