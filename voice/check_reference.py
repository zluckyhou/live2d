#!/usr/bin/env python3
"""Check that the user provided reference audio before GPT-SoVITS inference."""

from __future__ import annotations

import sys
from pathlib import Path

AUDIO_SUFFIXES = {".wav", ".mp3", ".flac", ".ogg", ".m4a", ".aac", ".opus"}
REFERENCE_DIR = Path(__file__).resolve().parent / "reference"


def list_reference_audio() -> list[Path]:
    if not REFERENCE_DIR.is_dir():
        return []
    return sorted(
        path
        for path in REFERENCE_DIR.iterdir()
        if path.is_file() and path.suffix.lower() in AUDIO_SUFFIXES
    )


def main() -> int:
    files = list_reference_audio()
    if not files:
        print(
            "未找到参考音频。请把你自己录制、或你有权使用的录音放到 "
            f"{REFERENCE_DIR} 后再运行 GPT-SoVITS。",
            file=sys.stderr,
        )
        print(
            "不要使用官方干员语音或其他没有权利使用的游戏音频。",
            file=sys.stderr,
        )
        return 1

    print("已找到参考音频：")
    for path in files:
        print(f"  {path.name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
