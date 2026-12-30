#!/usr/bin/env python3
"""Analyze creator publishing logs (UTF-8 CSV) across 4 attribution dimensions.

Zero third-party dependencies (Python 3 standard library only).
Computes engagement_rate and save_rate, aggregates medians/means across
platform, source_type, carrier, cover_layout, and hook_type, and flags
low-sample groups (default count < 3) to prevent small-sample misattribution.
"""

from __future__ import annotations

import argparse
import csv
import json
import statistics
import sys
from collections import defaultdict
from pathlib import Path


DIMENSIONS = [
    ("platform", "平台 (platform)"),
    ("source_type", "选题来源 (source_type)"),
    ("carrier", "载体形态 (carrier)"),
    ("cover_layout", "封面构图 (cover_layout)"),
    ("hook_type", "开头钩子 (hook_type)"),
]

INTERACTION_COLS = ("likes", "saves", "comments", "shares")


def parse_number(raw: str | None) -> float | None:
    if raw is None:
        return None
    cleaned = raw.strip().replace(",", "")
    if not cleaned:
        return None
    try:
        return float(cleaned)
    except ValueError:
        return None


def parse_rate(raw: str | None) -> float | None:
    if raw is None:
        return None
    cleaned = raw.strip().replace(",", "")
    if not cleaned:
        return None
    is_percent = cleaned.endswith("%")
    if is_percent:
        cleaned = cleaned[:-1].strip()
    try:
        val = float(cleaned)
    except ValueError:
        return None
    if val < 0:
        return None
    if is_percent or val > 1.0:
        if val > 100.0:
            return None
        val = val / 100.0
    return val


def summarize_rows(rows: list[dict], min_sample: int) -> dict:
    count = len(rows)
    views_list = [r["views"] for r in rows]
    eng_list = [r["engagement_rate"] for r in rows]
    save_list = [r["save_rate"] for r in rows]
    comp_list = [r["completion_rate"] for r in rows if r["completion_rate"] is not None]

    return {
        "count": count,
        "low_sample": count < min_sample,
        "views_median": round(statistics.median(views_list), 1),
        "views_mean": round(statistics.mean(views_list), 1),
        "engagement_rate_mean": round(statistics.mean(eng_list), 4),
        "engagement_rate_median": round(statistics.median(eng_list), 4),
        "save_rate_mean": round(statistics.mean(save_list), 4),
        "save_rate_median": round(statistics.median(save_list), 4),
        "completion_rate_mean": round(statistics.mean(comp_list), 4) if comp_list else None,
        "completion_rate_count": len(comp_list),
    }


def analyze_csv(path: Path, min_sample: int) -> tuple[dict, int]:
    try:
        raw_text = path.read_text(encoding="utf-8-sig")
    except OSError as exc:
        return {"ok": False, "error": f"cannot read file: {exc}", "file": str(path)}, 2

    if not raw_text.strip():
        return {"ok": False, "error": "CSV file is empty", "file": str(path)}, 1

    reader = csv.DictReader(raw_text.splitlines())
    if not reader.fieldnames:
        return {"ok": False, "error": "CSV header row is missing", "file": str(path)}, 1

    # Normalize column names to lowercase stripped keys.
    header_map: dict[str, str] = {}
    for col in reader.fieldnames:
        if col is None:
            continue
        norm = col.strip().lower()
        if norm:
            header_map[norm] = col

    if "views" not in header_map:
        return {
            "ok": False,
            "error": "missing required column: views",
            "file": str(path),
            "found_columns": sorted(header_map.keys()),
        }, 1

    missing_optional = [
        col
        for col in ("date", "platform", "title", "source_type", "carrier", "cover_layout", "hook_type", *INTERACTION_COLS, "completion_rate")
        if col not in header_map
    ]

    valid_rows: list[dict] = []
    skipped_rows: list[dict] = []
    dates: list[str] = []

    for csv_row_num, raw_row in enumerate(reader, start=2):
        def get_val(norm_key: str) -> str:
            orig = header_map.get(norm_key)
            if orig is None:
                return ""
            val = raw_row.get(orig)
            return val.strip() if isinstance(val, str) else ""

        views = parse_number(get_val("views"))
        if views is None or views <= 0:
            skipped_rows.append({"row": csv_row_num, "reason": "views missing, invalid, or <= 0"})
            continue

        interactions: dict[str, float] = {}
        invalid_notes: list[str] = []
        for col in INTERACTION_COLS:
            raw_v = get_val(col)
            if not raw_v:
                interactions[col] = 0.0
            else:
                parsed = parse_number(raw_v)
                if parsed is None or parsed < 0:
                    interactions[col] = 0.0
                    invalid_notes.append(f"{col}={raw_v!r} ignored as 0")
                else:
                    interactions[col] = parsed

        raw_comp = get_val("completion_rate")
        comp_rate = parse_rate(raw_comp) if raw_comp else None
        if raw_comp and comp_rate is None:
            invalid_notes.append(f"completion_rate={raw_comp!r} ignored")

        date_str = get_val("date")
        if date_str:
            dates.append(date_str)

        total_interactions = sum(interactions.values())
        entry = {
            "row": csv_row_num,
            "date": date_str or None,
            "title": get_val("title") or f"Row {csv_row_num}",
            "views": views,
            "likes": interactions["likes"],
            "saves": interactions["saves"],
            "comments": interactions["comments"],
            "shares": interactions["shares"],
            "engagement_rate": total_interactions / views,
            "save_rate": interactions["saves"] / views,
            "completion_rate": comp_rate,
            "notes": invalid_notes,
        }
        for dim_key, _ in DIMENSIONS:
            if dim_key in header_map:
                entry[dim_key] = get_val(dim_key) or "(未标注)"
            else:
                entry[dim_key] = None
        valid_rows.append(entry)

    if not valid_rows:
        return {
            "ok": False,
            "error": "no valid data rows with positive views",
            "file": str(path),
            "skipped_rows": skipped_rows,
        }, 1

    overall = summarize_rows(valid_rows, min_sample=min_sample)

    by_dimension: dict[str, list[dict]] = {}
    for dim_key, _ in DIMENSIONS:
        if dim_key not in header_map:
            continue
        buckets: dict[str, list[dict]] = defaultdict(list)
        for row in valid_rows:
            buckets[row[dim_key]].append(row)
        group_summaries = []
        for group_name, group_rows in buckets.items():
            stats = summarize_rows(group_rows, min_sample=min_sample)
            group_summaries.append({"group": group_name, **stats})
        # Sort: sufficient samples first, then by engagement_rate_median desc, then views_median desc.
        group_summaries.sort(
            key=lambda item: (item["low_sample"], -item["engagement_rate_median"], -item["views_median"], item["group"])
        )
        by_dimension[dim_key] = group_summaries

    sorted_dates = sorted(dates)
    date_range = {"start": sorted_dates[0], "end": sorted_dates[-1]} if sorted_dates else None

    result = {
        "ok": True,
        "file": str(path),
        "min_sample": min_sample,
        "summary": {
            "valid_rows": len(valid_rows),
            "skipped_rows": len(skipped_rows),
            "date_range": date_range,
            "missing_optional_columns": missing_optional,
            "overall": overall,
        },
        "dimensions": by_dimension,
        "skipped_details": skipped_rows,
    }
    return result, 0


def fmt_pct(value: float | None) -> str:
    if value is None:
        return "-"
    return f"{value * 100:.2f}%"


def print_human_report(result: dict) -> None:
    if not result["ok"]:
        print(f"analyze_retro: FAIL ({result.get('file', '')}) -> {result['error']}", file=sys.stderr)
        if result.get("found_columns"):
            print(f"  found_columns: {', '.join(result['found_columns'])}", file=sys.stderr)
        if result.get("skipped_rows"):
            print(f"  skipped_rows: {len(result['skipped_rows'])}", file=sys.stderr)
        return

    summary = result["summary"]
    overall = summary["overall"]
    min_sample = result["min_sample"]

    print(f"# 发布数据复盘统计（{result['file']}）")
    dr = summary["date_range"]
    dr_text = f"{dr['start']} 至 {dr['end']}" if dr else "未提供日期"
    print(
        f"- 有效样本：{summary['valid_rows']} 条 | 跳过异常行：{summary['skipped_rows']} 条 | "
        f"时间范围：{dr_text} | 小样本阈值：count < {min_sample}"
    )
    print(
        f"- 整体基线：浏览中位数 {overall['views_median']} | "
        f"互动率中位数 {fmt_pct(overall['engagement_rate_median'])}（均值 {fmt_pct(overall['engagement_rate_mean'])}）| "
        f"收藏率中位数 {fmt_pct(overall['save_rate_median'])} | "
        f"完播率均值 {fmt_pct(overall['completion_rate_mean'])}"
    )
    if summary["missing_optional_columns"]:
        print(f"- 缺失可选列：{', '.join(summary['missing_optional_columns'])}")

    dim_labels = dict(DIMENSIONS)
    for dim_key, groups in result["dimensions"].items():
        print(f"\n## {dim_labels.get(dim_key, dim_key)}")
        print("| 分组 | 样本数 | 样本状态 | 浏览中位数 | 互动率均值 | 互动率中位数 | 收藏率均值 | 收藏率中位数 | 完播率均值 |")
        print("|---|---:|---|---:|---:|---:|---:|---:|---:|")
        for g in groups:
            status = f"样本不足 (<{min_sample})" if g["low_sample"] else "达标"
            print(
                f"| {g['group']} | {g['count']} | {status} | {g['views_median']} | "
                f"{fmt_pct(g['engagement_rate_mean'])} | {fmt_pct(g['engagement_rate_median'])} | "
                f"{fmt_pct(g['save_rate_mean'])} | {fmt_pct(g['save_rate_median'])} | "
                f"{fmt_pct(g['completion_rate_mean'])} |"
            )

    if result["skipped_details"]:
        print("\n## 跳过的异常行")
        for item in result["skipped_details"]:
            print(f"- 第 {item['row']} 行：{item['reason']}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Analyze creator publishing CSV logs across platform, source_type, carrier, cover_layout, and hook_type with small-sample flags."
    )
    parser.add_argument("csv_file", help="Path to the UTF-8 CSV publishing log.")
    parser.add_argument(
        "--min-sample",
        type=int,
        default=3,
        help="Minimum sample count per group before flagging low_sample=true (default: 3).",
    )
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON report.")
    args = parser.parse_args()

    if args.min_sample < 1:
        msg = "--min-sample must be >= 1"
        if args.json:
            print(json.dumps({"ok": False, "error": msg}, ensure_ascii=False, indent=2))
        else:
            print(f"analyze_retro: {msg}", file=sys.stderr)
        return 2

    path = Path(args.csv_file)
    if not path.is_file():
        if args.json:
            print(json.dumps({"ok": False, "error": "file not found", "file": str(path)}, ensure_ascii=False, indent=2))
        else:
            print(f"analyze_retro: file not found: {path}", file=sys.stderr)
        return 2

    result, exit_code = analyze_csv(path, min_sample=args.min_sample)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_human_report(result)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
