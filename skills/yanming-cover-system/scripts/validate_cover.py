#!/usr/bin/env python3
"""Validate PNG, JPEG, or WebP dimensions against the Yanming 3:4 cover contract.

Zero third-party dependencies (Python 3 standard library only).
Computes dynamic pixel safe-area coordinates and thumbnail preview size.
"""

from __future__ import annotations

import argparse
import json
import struct
import sys
from pathlib import Path


SIDE_MARGIN_RATIO = 0.067
TOP_MARGIN_RATIO = 0.067
BOTTOM_MARGIN_RATIO = 0.125
THUMBNAIL_PREVIEW_WIDTH = 270


def png_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as handle:
        signature = handle.read(24)
    if len(signature) < 24 or signature[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("Invalid PNG file")
    return struct.unpack(">II", signature[16:24])


def jpeg_size(path: Path) -> tuple[int, int]:
    with path.open("rb") as handle:
        if handle.read(2) != b"\xff\xd8":
            raise ValueError("Invalid JPEG file")

        while True:
            byte = handle.read(1)
            if not byte:
                break
            if byte != b"\xff":
                continue

            marker = handle.read(1)
            while marker == b"\xff":
                marker = handle.read(1)
            if not marker:
                break

            marker_value = marker[0]
            if marker_value in {0xD8, 0xD9}:
                continue
            if 0xD0 <= marker_value <= 0xD7 or marker_value == 0x01:
                continue

            length_bytes = handle.read(2)
            if len(length_bytes) != 2:
                break
            segment_length = struct.unpack(">H", length_bytes)[0]
            if segment_length < 2:
                raise ValueError("Invalid JPEG segment")

            if marker_value in {
                0xC0,
                0xC1,
                0xC2,
                0xC3,
                0xC5,
                0xC6,
                0xC7,
                0xC9,
                0xCA,
                0xCB,
                0xCD,
                0xCE,
                0xCF,
            }:
                data = handle.read(5)
                if len(data) != 5:
                    break
                height, width = struct.unpack(">HH", data[1:5])
                return width, height

            handle.seek(segment_length - 2, 1)

    raise ValueError("JPEG dimensions not found")


def webp_size(path: Path) -> tuple[int, int]:
    """Parse WebP canvas dimensions from VP8X, VP8L, or VP8  chunks."""
    with path.open("rb") as handle:
        header = handle.read(12)
        if len(header) < 12 or header[:4] != b"RIFF" or header[8:12] != b"WEBP":
            raise ValueError("Invalid WebP file")

        while True:
            chunk_header = handle.read(8)
            if len(chunk_header) < 8:
                break
            fourcc = chunk_header[:4]
            chunk_size = struct.unpack("<I", chunk_header[4:8])[0]

            if fourcc == b"VP8X":
                if chunk_size < 10:
                    raise ValueError("Invalid VP8X chunk")
                data = handle.read(10)
                if len(data) < 10:
                    raise ValueError("Truncated VP8X chunk")
                width = 1 + (data[4] | (data[5] << 8) | (data[6] << 16))
                height = 1 + (data[7] | (data[8] << 8) | (data[9] << 16))
                return width, height

            if fourcc == b"VP8L":
                if chunk_size < 5:
                    raise ValueError("Invalid VP8L chunk")
                data = handle.read(5)
                if len(data) < 5 or data[0] != 0x2F:
                    raise ValueError("Invalid VP8L signature")
                bits = struct.unpack("<I", data[1:5])[0]
                width = (bits & 0x3FFF) + 1
                height = ((bits >> 14) & 0x3FFF) + 1
                return width, height

            if fourcc == b"VP8 ":
                if chunk_size < 10:
                    raise ValueError("Invalid VP8 chunk")
                data = handle.read(10)
                if len(data) < 10:
                    raise ValueError("Truncated VP8 chunk")
                if data[3:6] != b"\x9d\x01\x2a":
                    raise ValueError("Invalid VP8 keyframe start code")
                raw_w, raw_h = struct.unpack("<HH", data[6:10])
                width = raw_w & 0x3FFF
                height = raw_h & 0x3FFF
                return width, height

            skip = chunk_size + (chunk_size & 1)
            handle.seek(skip, 1)

    raise ValueError("WebP dimensions not found")


def detect_and_read_size(path: Path) -> tuple[str, int, int]:
    with path.open("rb") as handle:
        head = handle.read(12)

    if head.startswith(b"\x89PNG\r\n\x1a\n"):
        w, h = png_size(path)
        return "png", w, h
    if head.startswith(b"\xff\xd8"):
        w, h = jpeg_size(path)
        return "jpeg", w, h
    if len(head) >= 12 and head[:4] == b"RIFF" and head[8:12] == b"WEBP":
        w, h = webp_size(path)
        return "webp", w, h

    raise ValueError("Supported formats: PNG, JPEG, WebP")


def compute_safe_area_px(width: int, height: int) -> dict[str, int]:
    left = round(width * SIDE_MARGIN_RATIO)
    right = round(width * SIDE_MARGIN_RATIO)
    top = round(height * TOP_MARGIN_RATIO)
    bottom = round(height * BOTTOM_MARGIN_RATIO)
    return {
        "left": left,
        "right": right,
        "top": top,
        "bottom": bottom,
        "inner_x": left,
        "inner_y": top,
        "inner_width": max(0, width - left - right),
        "inner_height": max(0, height - top - bottom),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Require an exact 3:4 image (PNG/JPEG/WebP) at or above publication size."
    )
    parser.add_argument("image", type=Path)
    parser.add_argument("--min-width", type=int, default=1080)
    parser.add_argument("--min-height", type=int, default=1440)
    args = parser.parse_args()

    try:
        fmt, width, height = detect_and_read_size(args.image)
    except (OSError, ValueError) as error:
        print(json.dumps({"pass": False, "error": str(error)}, ensure_ascii=False, indent=2))
        return 2

    if width <= 0 or height <= 0:
        print(json.dumps({"pass": False, "error": "Invalid image dimensions"}, ensure_ascii=False, indent=2))
        return 2

    exact_ratio = width * 4 == height * 3
    minimum_size = width >= args.min_width and height >= args.min_height
    safe_area_px = compute_safe_area_px(width, height)
    thumbnail_preview_px = {
        "width": THUMBNAIL_PREVIEW_WIDTH,
        "height": round(THUMBNAIL_PREVIEW_WIDTH * height / width),
    }

    result = {
        "file": str(args.image),
        "format": fmt,
        "width": width,
        "height": height,
        "ratio": round(width / height, 6),
        "exact_3_by_4": exact_ratio,
        "minimum_size": minimum_size,
        "safe_area_px": safe_area_px,
        "thumbnail_preview_px": thumbnail_preview_px,
        "pass": exact_ratio and minimum_size,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if result["pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
