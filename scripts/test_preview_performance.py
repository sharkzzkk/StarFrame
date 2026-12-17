#!/usr/bin/env python3
"""Benchmark StarFrame's preview path against a supplied video.

Measures software decode + scale at the Android preview sizes. An optional
already-generated proxy can also be benchmarked. This is a desktop FFmpeg test,
not an Android UI/GPU test.

Run: python3 scripts/test_preview_performance.py /path/to/video.mp4 [--runs 3] [--proxy proxy.mp4]
"""
from __future__ import annotations

import argparse
import json
import re
import statistics
import subprocess
import shutil
import sys
from pathlib import Path


def run(command: list[str]) -> subprocess.CompletedProcess[str]:
    try:
        result = subprocess.run(command, text=True, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, check=False, timeout=90)
    except subprocess.TimeoutExpired as error:
        raise RuntimeError(f"FFmpeg test exceeded 90 seconds: {' '.join(command)}") from error
    if result.returncode:
        raise RuntimeError(
            f"Command failed ({result.returncode}): {' '.join(command)}\n"
            f"{result.stderr[-3500:]}"
        )
    return result


def probe(path: Path) -> dict:
    result = run([
        "ffprobe", "-v", "error", "-select_streams", "v:0",
        "-show_entries", "stream=codec_name,width,height,avg_frame_rate,r_frame_rate,nb_frames,duration,pix_fmt",
        "-of", "json", str(path),
    ])
    streams = json.loads(result.stdout).get("streams", [])
    if not streams:
        raise RuntimeError("No video stream found")
    return streams[0]


def fps_of(rate: str) -> float:
    try:
        numerator, denominator = rate.split("/", 1)
        return float(numerator) / max(float(denominator), 1.0)
    except (ValueError, ZeroDivisionError):
        return 0.0


def decode_speed(path: Path, short_side: int, runs: int) -> list[float]:
    speeds: list[float] = []
    for _ in range(runs):
        scale = (
            f"scale='if(gte(iw,ih),-2,{short_side})':"
            f"'if(gte(iw,ih),{short_side},-2)'"
        )
        result = run([
            "ffmpeg", "-hide_banner", "-nostats", "-benchmark", "-threads", "2",
            "-filter_threads", "2",
            "-i", str(path), "-vf", scale, "-an", "-sn", "-dn", "-f", "null", "-",
        ])
        match = re.findall(r"speed=\s*([0-9.]+)x", result.stderr)
        if not match:
            raise RuntimeError("FFmpeg did not report decode speed")
        speeds.append(float(match[-1]))
    return speeds


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--runs", type=int, default=1,
                        help="number of repeat runs per resolution (default: 1)")
    parser.add_argument("--proxy", type=Path, default=None,
                        help="optional existing proxy file to benchmark at 540px")
    args = parser.parse_args()
    video = args.video.resolve()
    if not video.is_file():
        print(f"Video not found: {video}", file=sys.stderr)
        return 2
    missing = [tool for tool in ("ffmpeg", "ffprobe") if shutil.which(tool) is None]
    if missing:
        print(f"Required tool(s) not found in PATH: {', '.join(missing)}", file=sys.stderr)
        return 2
    if args.runs < 1 or args.runs > 10:
        print("--runs must be between 1 and 10", file=sys.stderr)
        return 2

    info = probe(video)
    source_fps = fps_of(info.get("avg_frame_rate", "0/1")) or fps_of(info.get("r_frame_rate", "0/1"))
    if source_fps <= 0:
        print("Could not determine the source frame rate", file=sys.stderr)
        return 2
    print("SOURCE")
    print(f"  codec: {info.get('codec_name')} {info.get('pix_fmt', '')}")
    print(f"  frame size: {info.get('width')}x{info.get('height')}")
    print(f"  frame rate: {source_fps:.3f} fps")
    print(f"  reported frames: {info.get('nb_frames', 'unknown')}")
    print("\nSOFTWARE DECODE + SCALE")

    all_pass = True
    for short_side in (540, 360):
        speeds = decode_speed(video, short_side, args.runs)
        median = statistics.median(speeds)
        fps = median * source_fps
        status = "PASS" if median >= 1.0 else "FAIL"
        all_pass &= median >= 1.0
        run_text = ", ".join(f"{speed:.2f}x" for speed in speeds)
        print(f"  {short_side:>3}px: median {median:.2f}x ({fps:.1f} fps) [{status}] runs={run_text}")

    if args.proxy is not None:
        proxy = args.proxy.resolve()
        if not proxy.is_file():
            print(f"Proxy not found: {proxy}", file=sys.stderr)
            return 2
        proxy_info = probe(proxy)
        print("\nEXISTING PROXY DECODE")
        print(f"  proxy: {proxy_info.get('codec_name')} {proxy_info.get('width')}x{proxy_info.get('height')}")
        print(f"  proxy size: {proxy.stat().st_size / (1024 * 1024):.2f} MiB")
        speeds = decode_speed(proxy, 540, args.runs)
        median = statistics.median(speeds)
        proxy_fps = fps_of(proxy_info.get("avg_frame_rate", "0/1")) or source_fps
        fps = median * proxy_fps
        status = "PASS" if median >= 1.0 else "FAIL"
        all_pass &= median >= 1.0
        print(f"  proxy decode: median {median:.2f}x ({fps:.1f} fps) [{status}]")

    print("\nRESULT")
    print("  PASS: all tested FFmpeg software decode paths reached real-time speed." if all_pass
          else "  FAIL: at least one tested decode path was below real time.")
    print("  LIMIT: this does not measure Android MediaCodec, Compose rendering, GPU upload, or device thermals.")
    return 0 if all_pass else 1


if __name__ == "__main__":
    raise SystemExit(main())
