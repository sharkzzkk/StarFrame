# StarFrame preview performance — second optimization pass

## What changed

- Replaced the playback bitmap ring with a bounded, ownership-aware pool. A bitmap is not reused while it is being decoded, queued, displayed, or in the two-vsync retirement window.
- Kept the ready-frame queue bounded at two frames to limit latency and memory use.
- Fixed look-ahead handling: the first future frame is retained rather than accidentally consumed and lost when an earlier due frame is also waiting.
- Moved playback bitmap-pool allocation off the UI thread and added device-side diagnostics to Logcat (`StarFrame`): displayed preview FPS, skipped timeline frames, and average/maximum time for the native frame request plus bitmap copy.
- Adjusted mobile proxy sizing so the *short side* is at least 540 px when the source allows it. A 1080×1080 source now gets a 540×540 proxy instead of 960×960; landscape 1080p remains 960×540, and 4K remains 960×540. The proxy cache profile key was bumped so older, larger proxies are not silently reused.
- Expanded `scripts/test_preview_performance.py` to benchmark the two Android preview sizes and optionally an existing proxy.

## Video used

`1000099932.mp4`: HEVC Main, 1080×1080, 60 FPS, 61.183 s, 3,671 video frames.

## Measured results in this environment (three separate single-run executions)

| Test path | Result | Equivalent throughput |
|---|---:|---:|
| Original HEVC, decode + scale to 540 px | 7.36–7.93× real time | 442–476 FPS |
| Original HEVC, decode + scale to 360 px | 7.43–7.91× real time | 446–475 FPS |
| H.264 540×540 proxy, decode + scale | 43.60–47.60× real time | 2,616–2,856 FPS |

An isolated proxy-generation run produced a 540×540 H.264 file of 3.84 MiB in 15.55 s. This is background preparation, not the time required for each playback.

The benchmark command used FFmpeg software decode and a null video sink. These results show that decode/scale is faster than real time on this host; they do **not** measure Android MediaCodec, the Compose UI, GPU bitmap upload, phone thermals, or actual device FPS.

## Validation performed

- Python benchmark script: syntax check passed.
- Benchmark on the supplied HEVC video at 540 px and 360 px: passed (>1× real time).
- Benchmark on the generated 540×540 H.264 proxy: passed (46× real time in this run).
- Kotlin syntax scan: no parser/syntax diagnostics in the edited file. The isolated bitmap-pool/coroutine helper compiled against stubs.
- Full Android Gradle compile: **not completed**. The wrapper distribution was not present locally and `services.gradle.org` could not be resolved in this environment.
- Rust unit tests: **not run** because `cargo`/`rustc` are not installed in this environment.
- On-device playback: **not verified**; an Android device/emulator was not available.

## Run the test

From the repository root:

```bash
python3 scripts/test_preview_performance.py /path/to/video.mp4
```

To include an existing proxy:

```bash
python3 scripts/test_preview_performance.py /path/to/video.mp4 --proxy /path/to/proxy.mp4
```

Use `--runs 3` for three repeats per path. The script exits with status 1 if any tested path falls below real-time decode/scale speed.
