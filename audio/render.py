"""从 clips.csv 合成环境声与拟音。只有显式传入 --music 才加入本地歌曲。"""

import argparse
import csv
import hashlib
import math
from pathlib import Path
import subprocess
import sys

import numpy as np
import soundfile as sf


ROOT = Path(__file__).resolve().parent
RATE = 48_000
SAMPLES = 10_281_647  # 每声道。原声音轨比 12,852 帧的画面长 47 个采样。
FX_SHA256 = "e26742f43693145efb79d5b4b17922ee83e86b5af77821ee41120a7f2b39cd93"


def table(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def decibels(value):
    value = float(value)
    if not math.isfinite(value) or not -120 <= value <= 36:
        raise ValueError("电平调整范围为 -120 到 +36 dB")
    return value


def effects():
    bus = np.zeros((SAMPLES, 2), dtype="<f4")
    limits = {}
    for row in table("clips.csv"):
        name = row["file"]
        if Path(name).name != name or Path(name).suffix.lower() != ".wav":
            raise ValueError(f"片段名无效 {name}")
        clip, rate = sf.read(ROOT / "clips" / name, dtype="float32", always_2d=True)
        if rate != RATE or clip.shape[1] != 2 or not len(clip):
            raise ValueError(f"片段须为 48 kHz 立体声 WAV，检查 {name}")
        start = int(row["start_sample"])
        end = start + len(clip)
        if start < 0 or end > SAMPLES:
            raise ValueError(f"片段超出时间线 {name}")
        limits[name] = start, end
        gain = decibels(row["gain_db"])
        if gain:
            clip *= 10 ** (gain / 20)
        region = bus[start:end]
        if region.any():
            region += clip
        else:
            region[:] = clip  # 空白处直接复制，保留浮点数的正零和负零。
    return bus, limits


def verify(bus, limits):
    cues = table("cues.csv")
    if len(limits) != 48 or len(cues) != 113:
        raise ValueError("原版应有 48 段声音和 113 个同步点")
    for cue in cues:
        start, end = limits[cue["file"]]
        if not start <= int(cue["spot_sample"]) < end:
            raise ValueError(f"同步点不在片段内 {cue['cue']}")
    if hashlib.sha256(bus.tobytes()).hexdigest() != FX_SHA256:
        raise ValueError("合成波形与原版不一致。检查片段、电平和时间表")
    print("核验通过，48 个片段、113 个同步点，纯音效的逐样本校验值与原版一致。")


def local_music(path, db, fit):
    import imageio_ffmpeg

    if str(path).startswith(("//", "\\\\")) or not path.is_file():
        raise ValueError("请传入本地音频文件")
    # 只取第一条音轨。解码上限略大于片长，以便识别过长的输入。
    command = [
        imageio_ffmpeg.get_ffmpeg_exe(), "-nostdin", "-v", "error",
        "-protocol_whitelist", "file,pipe", "-i", str(path.resolve()),
        "-map", "0:a:0", "-af", f"volume={db}dB",
        "-ar", str(RATE), "-ac", "2", "-t", str(SAMPLES / RATE + 1),
        "-f", "f32le", "pipe:1",
    ]
    raw = subprocess.check_output(command)
    track = np.frombuffer(raw, dtype="<f4").reshape(-1, 2)
    if not len(track):
        raise ValueError("未读到音频")
    if len(track) == SAMPLES:
        return track
    if not fit:
        raise ValueError("歌曲长度与时间线不同。允许在尾部补静音或截短时请加 --fit")
    if len(track) > SAMPLES:
        print("歌曲已从尾部截短。")
        return track[:SAMPLES]
    print(f"已在歌曲尾部补入 {SAMPLES - len(track)} 个静音采样。")
    return np.pad(track, ((0, SAMPLES - len(track)), (0, 0)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--verify", action="store_true", help="核对原版纯音效，不写文件")
    mode.add_argument("--out", type=Path, help="新建 32 位浮点 WAV")
    parser.add_argument("--music", type=Path, help="自行提供的本地音频")
    parser.add_argument("--music-db", type=decibels, help="歌曲增益，默认 -2.35 dB")
    parser.add_argument("--fx-db", type=decibels, default=0, help="音效总增益，默认 0 dB")
    parser.add_argument("--fit", action="store_true", help="允许在歌曲末尾截短或补静音")
    args = parser.parse_args()
    if (args.fit or args.music_db is not None) and not args.music:
        parser.error("--fit 和 --music-db 需要 --music")
    if args.verify and (args.music or args.fx_db):
        parser.error("--verify 仅用于原版纯音效")
    if args.out and (args.out.suffix.lower() != ".wav" or args.out.exists()):
        parser.error("请指定尚不存在的 .wav 输出文件")
    mix, limits = effects()
    if args.verify:
        verify(mix, limits)
        return
    if args.fx_db:
        mix *= 10 ** (args.fx_db / 20)
    if args.music:
        db = -2.35 if args.music_db is None else args.music_db
        mix += local_music(args.music, db, args.fit)
    peak = float(np.abs(mix).max())
    if not math.isfinite(peak) or peak > 1:
        raise ValueError("峰值超出范围，请检查输入或降低 --music-db、--fx-db")
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with args.out.open("xb") as stream:
        sf.write(stream, mix, RATE, format="WAV", subtype="FLOAT")
    print(f"已写入 {args.out}，每声道 {SAMPLES} 个采样，峰值 {peak:.5f}。")


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.CalledProcessError) as error:
        sys.exit(f"音频处理失败，{error}")
