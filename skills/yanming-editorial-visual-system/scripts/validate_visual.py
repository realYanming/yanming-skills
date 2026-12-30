#!/usr/bin/env python3
"""Validate PNG, JPEG, or WebP editorial visuals against presets or target ratios.

Zero third-party dependencies (Python 3 standard library only).
Supports preset names, platform aliases, custom ratios, layout_family classification,
and dynamic pixel safe-area calculation synced with references/output-presets.yaml.
"""

from __future__ import annotations

import argparse
import json
import struct
import sys
from pathlib import Path
from typing import Any


PLATFORM_ALIASES: dict[str, str] = {
    "x_article": "article_hero",
    "wechat_article": "wechat_cover",
    "blog": "article_hero",
    "newsletter": "article_hero",
    "substack": "article_hero",
    "xhs_card": "portrait_3_4",
    "wechat_card": "portrait_3_4",
}

PRESETS: dict[str, dict[str, Any]] = {
    "article_hero": {
        "asset_type": "article_cover",
        "aspect_ratio": "5:2",
        "target_size": (1500, 600),
        "layout_family": "panoramic",
        "safe_area": {"top": 0.08, "bottom": 0.08, "left": 0.06, "right": 0.06},
    },
    "wechat_cover": {
        "asset_type": "article_cover",
        "aspect_ratio": "2.35:1",
        "target_size": (900, 383),
        "layout_family": "panoramic",
        "safe_area": {"top": 0.08, "bottom": 0.08, "left": 0.07, "right": 0.07},
    },
    "editorial_landscape": {
        "asset_type": "inline_illustration",
        "aspect_ratio": "16:10",
        "target_size": (1600, 1000),
        "layout_family": "landscape",
        "safe_area": {"top": 0.07, "bottom": 0.07, "left": 0.06, "right": 0.06},
    },
    "standard_wide": {
        "asset_type": "inline_illustration",
        "aspect_ratio": "16:9",
        "target_size": (1600, 900),
        "layout_family": "landscape",
        "safe_area": {"top": 0.07, "bottom": 0.07, "left": 0.06, "right": 0.06},
    },
    "editorial_square": {
        "asset_type": "editorial_infographic",
        "aspect_ratio": "1:1",
        "target_size": (1080, 1080),
        "layout_family": "square",
        "safe_area": {"top": 0.08, "bottom": 0.08, "left": 0.08, "right": 0.08},
    },
    "portrait_editorial": {
        "asset_type": "editorial_infographic",
        "aspect_ratio": "4:5",
        "target_size": (1080, 1350),
        "layout_family": "portrait",
        "safe_area": {"top": 0.07, "bottom": 0.09, "left": 0.08, "right": 0.08},
    },
    "portrait_3_4": {
        "asset_type": "editorial_infographic",
        "aspect_ratio": "3:4",
        "target_size": (1080, 1440),
        "layout_family": "portrait",
        "safe_area": {"top": 0.07, "bottom": 0.09, "left": 0.08, "right": 0.08},
    },
}

DEFAULT_SAFE_AREA_BY_FAMILY: dict[str, dict[str, float]] = {
    "panoramic": {"top": 0.08, "bottom": 0.08, "left": 0.06, "right": 0.06},
    "landscape": {"top": 0.07, "bottom": 0.07, "left": 0.06, "right": 0.06},
    "square": {"top": 0.08, "bottom": 0.08, "left": 0.08, "right": 0.08},
    "portrait": {"top": 0.07, "bottom": 0.09, "left": 0.08, "right": 0.08},
}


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


def parse_ratio(ratio_text: str) -> tuple[float, tuple[int, int] | None]:
    parts = ratio_text.strip().split(":")
    if len(parts) != 2:
        raise ValueError(f"Invalid ratio format '{ratio_text}'. Expected w:h (e.g. 16:10 or 2.35:1).")
    try:
        rw = float(parts[0])
        rh = float(parts[1])
    except ValueError as exc:
        raise ValueError(f"Invalid numeric values in ratio '{ratio_text}'.") from exc
    if rw <= 0 or rh <= 0:
        raise ValueError(f"Ratio components must be positive: '{ratio_text}'.")

    int_pair: tuple[int, int] | None = None
    if rw.is_integer() and rh.is_integer():
        int_pair = (int(rw), int(rh))
    return rw / rh, int_pair


def classify_layout_family(ratio: float) -> str:
    if ratio >= 2.3:
        return "panoramic"
    if ratio >= 1.45:
        return "landscape"
    if ratio >= 0.9:
        return "square"
    return "portrait"


def compute_safe_area_px(width: int, height: int, safe_pct: dict[str, float]) -> dict[str, int]:
    left = round(width * safe_pct["left"])
    right = round(width * safe_pct["right"])
    top = round(height * safe_pct["top"])
    bottom = round(height * safe_pct["bottom"])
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
    all_preset_names = sorted(set(PRESETS.keys()) | set(PLATFORM_ALIASES.keys()))
    parser = argparse.ArgumentParser(
        description="Validate PNG/JPEG/WebP editorial visuals against output-presets.yaml or a target ratio."
    )
    parser.add_argument("image", type=Path, help="Path to PNG, JPEG, or WebP image.")
    parser.add_argument(
        "--preset",
        choices=all_preset_names,
        help="Preset name or platform alias (e.g. x_article, wechat_article, editorial_landscape, xhs_card).",
    )
    parser.add_argument(
        "--ratio",
        help="Target aspect ratio in w:h format (e.g. 16:10, 3:4, 2.35:1). Overrides --preset ratio if both are set.",
    )
    parser.add_argument(
        "--tolerance",
        type=float,
        default=0.015,
        help="Maximum allowed relative ratio deviation (default: 0.015).",
    )
    parser.add_argument("--min-width", type=int, default=None, help="Optional minimum pixel width.")
    parser.add_argument("--min-height", type=int, default=None, help="Optional minimum pixel height.")
    args = parser.parse_args()

    if not args.preset and not args.ratio:
        print(
            json.dumps(
                {"pass": False, "error": "Provide --preset <name> or --ratio <w:h>."},
                ensure_ascii=False,
                indent=2,
            )
        )
        return 2

    if args.tolerance < 0:
        print(json.dumps({"pass": False, "error": "--tolerance must be >= 0"}, ensure_ascii=False, indent=2))
        return 2

    try:
        fmt, width, height = detect_and_read_size(args.image)
    except (OSError, ValueError) as error:
        print(json.dumps({"pass": False, "error": str(error)}, ensure_ascii=False, indent=2))
        return 2

    if width <= 0 or height <= 0:
        print(json.dumps({"pass": False, "error": "Invalid image dimensions"}, ensure_ascii=False, indent=2))
        return 2

    resolved_preset_name: str | None = None
    preset_cfg: dict[str, Any] | None = None
    if args.preset:
        resolved_preset_name = PLATFORM_ALIASES.get(args.preset, args.preset)
        preset_cfg = PRESETS[resolved_preset_name]

    ratio_spec_str = args.ratio if args.ratio else str(preset_cfg["aspect_ratio"])
    try:
        target_ratio, int_pair = parse_ratio(ratio_spec_str)
    except ValueError as error:
        print(json.dumps({"pass": False, "error": str(error)}, ensure_ascii=False, indent=2))
        return 2

    actual_ratio = width / height
    rel_diff = abs(actual_ratio - target_ratio) / target_ratio
    exact_match = (width * int_pair[1] == height * int_pair[0]) if int_pair else (rel_diff < 1e-6)
    ratio_ok = exact_match or (rel_diff <= args.tolerance)

    actual_layout_family = classify_layout_family(actual_ratio)
    expected_layout_family = (
        preset_cfg["layout_family"] if (preset_cfg and not args.ratio) else classify_layout_family(target_ratio)
    )
    layout_family_ok = actual_layout_family == expected_layout_family

    min_size_ok = True
    if args.min_width is not None and width < args.min_width:
        min_size_ok = False
    if args.min_height is not None and height < args.min_height:
        min_size_ok = False

    safe_pct = (
        preset_cfg["safe_area"]
        if (preset_cfg and not args.ratio)
        else DEFAULT_SAFE_AREA_BY_FAMILY[actual_layout_family]
    )
    safe_area_px = compute_safe_area_px(width, height, safe_pct)

    passed = ratio_ok and layout_family_ok and min_size_ok
    result = {
        "file": str(args.image),
        "format": fmt,
        "width": width,
        "height": height,
        "actual_ratio": round(actual_ratio, 6),
        "target_ratio_spec": ratio_spec_str,
        "target_ratio": round(target_ratio, 6),
        "relative_error": round(rel_diff, 6),
        "tolerance": args.tolerance,
        "exact_match": exact_match,
        "ratio_ok": ratio_ok,
        "preset": args.preset,
        "resolved_preset": resolved_preset_name,
        "layout_family": actual_layout_family,
        "expected_layout_family": expected_layout_family,
        "safe_area_pct": {k: f"{round(v * 100)}%" for k, v in safe_pct.items()},
        "safe_area_px": safe_area_px,
        "minimum_size_ok": min_size_ok,
        "pass": passed,
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
