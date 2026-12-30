#!/usr/bin/env python3
"""Scan Chinese Markdown drafts for AI-style phrasing, punctuation redlines, and rhythm.

Zero third-party dependencies (Python 3 standard library only).
Supports human-readable output (default) and structured JSON (--json).
"""

from __future__ import annotations

import argparse
import glob
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


BANNED_PHRASES = [
    "但我更关心的是",
    "但问题是",
    "换句话说",
    "简单说",
    "这意味着",
    "所以我觉得",
    "你会发现",
    "本质上",
    "说白了就是",
    "翻译成人话",
    "值得注意的是",
    "需要注意的是",
    "不难发现",
    "综上所述",
    "总之",
    "此外",
    "与此同时",
    "至关重要",
    "深入探讨",
    "赋能",
    "抓手",
    "闭环",
    "家人们谁懂啊",
    "绝绝子",
    "抛光",
    "王炸",
    "重磅",
    "震撼",
    "炸裂",
    "惊艳",
    "体验丝滑",
    "丝滑",
    "我第一反应是",
    "我第一个念头是",
    "脑子里第一个想法是",
    "听起来不错对吧",
    "这才是真正的",
    "三件事",
    "三个理由",
    "三个点",
    "三层意思",
]

# Match longer phrases first so overlapping tokens (e.g. 体验丝滑 vs 丝滑) do not double-report.
BANNED_PHRASES_SORTED = sorted(BANNED_PHRASES, key=len, reverse=True)

BANNED_REGEXES = [
    ("在这个快速发展的...", re.compile(r"在这个[^。！？\n]{0,20}快速发展[^。！？\n]{0,20}")),
    ("随着...发展", re.compile(r"随着[^。！？\n]{0,30}(?:发展|普及|变化|升级)")),
    ("看起来...实际上...", re.compile(r"看起来[^。！？\n]{0,50}实际上")),
    ("真正值得看的不是...而是...", re.compile(r"真正值得[^。！？\n]{0,50}不是[^。！？\n]{0,50}而是")),
    ("真正值得学的不是...而是...", re.compile(r"真正值得[^。！？\n]{0,50}学[^。！？\n]{0,50}不是[^。！？\n]{0,50}而是")),
    ("关键不是...而是...", re.compile(r"关键[^。！？\n]{0,12}不是[^。！？\n]{0,50}而是")),
    ("问题不是...而是...", re.compile(r"问题[^。！？\n]{0,12}不是[^。！？\n]{0,50}而是")),
    ("最值得看的不是...而是...", re.compile(r"最值得[^。！？\n]{0,50}不是[^。！？\n]{0,50}而是")),
]

LIMITED_PATTERNS = [
    ("不是...而是...", re.compile(r"不是[^。！？\n]{0,60}而是")),
    ("真正的问题/重点/值得关注", re.compile(r"真正的(?:问题|重点)|真正值得关注")),
]

SKELETON_PATTERNS = [
    ("不是...而是...", re.compile(r"不是[^。！？\n]{0,60}而是")),
    ("看起来...实际上...", re.compile(r"看起来[^。！？\n]{0,50}实际上")),
    ("但问题是", re.compile(r"但问题是")),
    ("但我更关心的是", re.compile(r"但我更关心的是")),
    ("我更关心的是", re.compile(r"我更关心的是")),
    ("这意味着", re.compile(r"这意味着")),
    ("换句话说", re.compile(r"换句话说")),
    ("所以我觉得", re.compile(r"所以我觉得")),
    ("你会发现", re.compile(r"你会发现")),
    ("真正值得...不是...而是...", re.compile(r"真正值得[^。！？\n]{0,50}不是[^。！？\n]{0,50}而是")),
    ("关键不是...而是...", re.compile(r"关键[^。！？\n]{0,12}不是[^。！？\n]{0,50}而是")),
    ("问题不是...而是...", re.compile(r"问题[^。！？\n]{0,12}不是[^。！？\n]{0,50}而是")),
]

ABSTRACT_OPENERS = re.compile(r"^\s*(真正|关键|问题|所以|因此|这就|这里面|换句话说|简单说)")
LIST_ITEM_RE = re.compile(r"^\s*(?:[-*+]\s+|\d+[.)]\s+)")
HR_RE = re.compile(r"^\s*(?:[-*_]\s*){3,}$")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")
INLINE_CODE_RE = re.compile(r"(`+)(?!`)(.*?)(?<!`)\1", re.DOTALL)
MD_LINK_TARGET_RE = re.compile(r"\]\(([^)\n]+)\)")
URL_RE = re.compile(r"https?://[^\s)\]>\"']+")
ELLIPSIS_RE = re.compile(r"…{2,}")
SENTENCE_END_RE = re.compile(r"[。！？!?]+|(?<![0-9A-Za-z_])\.(?=\s|$)|(?<=[a-z])\.(?=\s+[A-Z\u4e00-\u9fff]|$)")


@dataclass
class Issue:
    file: str
    line: int
    severity: str
    category: str
    rule: str
    snippet: str
    suggestion: str


def _blank_preserving_newlines(segment: str) -> str:
    return "".join("\n" if ch == "\n" else " " for ch in segment)


def mask_markdown(text: str) -> tuple[str, set[int]]:
    """Mask YAML frontmatter, fenced code blocks, inline code, and URLs.

    Returns (masked_text, ignored_line_numbers_1based).
    masked_text keeps the exact character length and newline positions of text.
    """
    lines = text.splitlines(keepends=True)
    ignored_lines: set[int] = set()
    masked_lines: list[str] = []

    idx = 0
    total = len(lines)

    # Skip leading YAML frontmatter if present.
    if total >= 2 and lines[0].strip() == "---":
        closing = None
        for probe in range(1, total):
            if lines[probe].strip() in {"---", "..."}:
                closing = probe
                break
        if closing is not None:
            for fm_idx in range(0, closing + 1):
                ignored_lines.add(fm_idx + 1)
                masked_lines.append(_blank_preserving_newlines(lines[fm_idx]))
            idx = closing + 1

    in_fence = False
    fence_char = ""
    fence_len = 0

    while idx < total:
        line = lines[idx]
        lineno = idx + 1
        match = FENCE_RE.match(line)
        if not in_fence:
            if match:
                marker = match.group(1)
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
                ignored_lines.add(lineno)
                masked_lines.append(_blank_preserving_newlines(line))
            else:
                masked_lines.append(line)
        else:
            ignored_lines.add(lineno)
            masked_lines.append(_blank_preserving_newlines(line))
            if match:
                marker = match.group(1)
                if marker[0] == fence_char and len(marker) >= fence_len and line.strip() == marker:
                    in_fence = False
        idx += 1

    masked = "".join(masked_lines)

    # Mask inline code spans.
    masked = INLINE_CODE_RE.sub(lambda m: _blank_preserving_newlines(m.group(0)), masked)

    # Mask Markdown link target URLs while preserving link label text.
    def _mask_link_target(match: re.Match[str]) -> str:
        return "](" + _blank_preserving_newlines(match.group(1)) + ")"

    masked = MD_LINK_TARGET_RE.sub(_mask_link_target, masked)

    # Mask bare URLs.
    masked = URL_RE.sub(lambda m: _blank_preserving_newlines(m.group(0)), masked)

    return masked, ignored_lines


def line_number(text: str, offset: int) -> int:
    return text.count("\n", 0, offset) + 1


def compact_snippet(text: str, start: int, end: int, radius: int = 36) -> str:
    left = max(0, start - radius)
    right = min(len(text), end + radius)
    snippet = text[left:right].replace("\n", " ").strip()
    return re.sub(r"\s+", " ", snippet)


def is_body_line(line: str) -> bool:
    stripped = line.strip()
    if not stripped:
        return False
    if stripped.startswith(("#", ">", "|", "<!--", "![")):
        return False
    if LIST_ITEM_RE.match(line):
        return False
    if HR_RE.match(line):
        return False
    return True


def count_sentences(paragraph_masked: str) -> int:
    """Count sentences in a masked body paragraph without breaking decimals/versions."""
    cleaned = re.sub(r"\s+", " ", paragraph_masked).strip()
    if not cleaned:
        return 0
    matches = list(SENTENCE_END_RE.finditer(cleaned))
    if not matches:
        return 1
    count = len(matches)
    trailing = cleaned[matches[-1].end():].strip(" \t\r\n\"'”’）)》」』】]")
    if trailing:
        count += 1
    return count


def extract_body_paragraphs(text: str, masked_text: str, ignored_lines: set[int]) -> list[tuple[int, str, str]]:
    """Return list of (start_lineno, raw_paragraph, masked_paragraph) for body paragraphs."""
    raw_lines = text.splitlines()
    masked_lines = masked_text.splitlines()
    paragraphs: list[tuple[int, str, str]] = []

    buf_start: int | None = None
    buf_raw: list[str] = []
    buf_masked: list[str] = []

    def flush() -> None:
        nonlocal buf_start, buf_raw, buf_masked
        if buf_start is not None and buf_raw:
            paragraphs.append((buf_start, " ".join(buf_raw).strip(), " ".join(buf_masked).strip()))
        buf_start = None
        buf_raw = []
        buf_masked = []

    for idx, (raw_line, m_line) in enumerate(zip(raw_lines, masked_lines), start=1):
        if idx in ignored_lines or not is_body_line(raw_line):
            flush()
            continue
        if buf_start is None:
            buf_start = idx
        buf_raw.append(raw_line.strip())
        buf_masked.append(m_line.strip())
    flush()
    return paragraphs


def suggestion_for_rule(rule: str) -> str:
    if "exclamation" in rule:
        return "删除中文感叹号，靠事实和短句站住，改用句号收尾。"
    if "em-dash" in rule:
        return "删除破折号，需要停顿用句号断开，需要补充另起一句。"
    if "ellipsis" in rule:
        return "减少省略号，直接把结论或具体例子写完，用句号结束。"
    if "paragraph too long" in rule:
        return "拆成更短的自然段，每段控制在 1 到 4 句。"
    if any(token in rule for token in ["值得注意的是", "需要注意的是", "不难发现", "综上所述", "总之", "此外", "与此同时"]):
        return "删除过渡词，直接进入下一句；如果需要承接，用场景或动作连接。"
    if any(token in rule for token in ["至关重要", "深入探讨", "赋能", "抓手", "闭环", "在这个快速发展的", "随着...发展"]):
        return "换成具体事实或动作，不要用宏大背景和互联网黑话。"
    if any(token in rule for token in ["家人们谁懂啊", "绝绝子", "王炸", "重磅", "震撼", "炸裂", "惊艳"]):
        return "删掉空洞营销词，直接写具体变化、数字、时间或对比结果。"
    if "体验丝滑" in rule or "丝滑" in rule:
        return "写成可观察反馈：点下去多久响应、中间有没有卡顿或弹窗。"
    if "抛光" in rule:
        return "中文语境不写「抛光」，改说「细改视觉」「把细节改顺」或「继续改到能发布」。"
    if any(token in rule for token in ["三件事", "三个理由", "三个点", "三层意思"]):
        return "不要默认三点式。保留最有用的一两个动作，或按真实流程推进。"
    if "但问题是" in rule or "问题不是" in rule:
        return "把抽象转折改成具体卡点：写读者现在卡在哪里，或用一个短问题承接。"
    if "但我更关心的是" in rule or "我更关心的是" in rule:
        return "删掉自我声明，直接写那个具体现象；用场景、动作或观察开头。"
    if "换句话说" in rule or "简单说" in rule or "说白了就是" in rule or "翻译成人话" in rule:
        return "删除解释壳，保留后半句最具体的信息；不要再补总结句。"
    if "这意味着" in rule or "本质上" in rule:
        return "把结论落到可观察变化：谁的哪一步流程发生了什么变化。"
    if "所以我觉得" in rule:
        return "改成更轻的个人判断：我会先看/我会先改/我会暂时保留，不用宣布结论。"
    if "你会发现" in rule:
        return "不要替读者下发现结论；改成一个例子或一个可检查动作。"
    if "看起来" in rule and "实际上" in rule:
        return "拆掉工整反转。先写表面现象，再另起一句写真实影响，中间不用模板转折。"
    if "真正值得" in rule or "最值得" in rule:
        return "直接写值得看的对象，再补一个具体理由；不要套用对仗结构。"
    if "关键不是" in rule or "不是...而是" in rule:
        return "保留更有用的一边，删除对仗结构；如果要对比，用两个短句分别写。"
    if "这才是真正" in rule:
        return "降低口吻，不要盖章式定性；换成「这一步更容易被忽略」。"
    return "重写整段：用具体现象、读者场景、真实小动作或一个短问题推进。"


def scan_text(
    path: Path,
    text: str,
    recent_texts: dict[Path, str],
    *,
    check_punctuation: bool = True,
    check_paragraph: bool = True,
    max_sentences: int = 4,
    ellipsis_warn_threshold: int = 2,
) -> list[Issue]:
    issues: list[Issue] = []
    masked_text, ignored_lines = mask_markdown(text)
    file_str = str(path)

    # 1. Banned phrases (longest first, avoid overlapping duplicate hits).
    covered_spans: list[tuple[int, int]] = []
    for phrase in BANNED_PHRASES_SORTED:
        start = 0
        while True:
            idx = masked_text.find(phrase, start)
            if idx == -1:
                break
            end = idx + len(phrase)
            if not any(s <= idx and end <= e for s, e in covered_spans):
                covered_spans.append((idx, end))
                issues.append(
                    Issue(
                        file_str,
                        line_number(text, idx),
                        "fail",
                        "banned_phrase",
                        f"banned phrase: {phrase}",
                        compact_snippet(text, idx, end),
                        suggestion_for_rule(phrase),
                    )
                )
            start = end

    # 2. Banned regex templates.
    for label, pattern in BANNED_REGEXES:
        for match in pattern.finditer(masked_text):
            issues.append(
                Issue(
                    file_str,
                    line_number(text, match.start()),
                    "fail",
                    "banned_template",
                    f"banned template: {label}",
                    compact_snippet(text, match.start(), match.end()),
                    suggestion_for_rule(label),
                )
            )

    # 3. Limited patterns (at most 1 occurrence per document).
    for label, pattern in LIMITED_PATTERNS:
        matches = list(pattern.finditer(masked_text))
        if len(matches) > 1:
            for match in matches[1:]:
                issues.append(
                    Issue(
                        file_str,
                        line_number(text, match.start()),
                        "fail",
                        "overused_template",
                        f"overused template: {label} appears {len(matches)} times",
                        compact_snippet(text, match.start(), match.end()),
                        suggestion_for_rule(label),
                    )
                )

    # 4. Punctuation redlines (code blocks, inline code, URLs already masked).
    if check_punctuation:
        for match in re.finditer(r"！", masked_text):
            issues.append(
                Issue(
                    file_str,
                    line_number(text, match.start()),
                    "fail",
                    "punctuation",
                    "punctuation: Chinese exclamation mark (！)",
                    compact_snippet(text, match.start(), match.end()),
                    suggestion_for_rule("exclamation"),
                )
            )

        for match in re.finditer(r"——", masked_text):
            issues.append(
                Issue(
                    file_str,
                    line_number(text, match.start()),
                    "fail",
                    "punctuation",
                    "punctuation: Chinese em-dash (——)",
                    compact_snippet(text, match.start(), match.end()),
                    suggestion_for_rule("em-dash"),
                )
            )

        ellipsis_matches = list(ELLIPSIS_RE.finditer(masked_text))
        if len(ellipsis_matches) >= ellipsis_warn_threshold:
            for match in ellipsis_matches:
                issues.append(
                    Issue(
                        file_str,
                        line_number(text, match.start()),
                        "warn",
                        "punctuation",
                        f"punctuation: frequent ellipsis (……) appears {len(ellipsis_matches)} times",
                        compact_snippet(text, match.start(), match.end()),
                        suggestion_for_rule("ellipsis"),
                    )
                )

    # 5. Paragraph rhythm & consecutive abstract openers.
    paragraphs = extract_body_paragraphs(text, masked_text, ignored_lines)
    previous_abstract = False
    for start_line, raw_para, masked_para in paragraphs:
        is_abstract = bool(ABSTRACT_OPENERS.search(raw_para))
        if is_abstract and previous_abstract:
            issues.append(
                Issue(
                    file_str,
                    start_line,
                    "warn",
                    "opener_rhythm",
                    "consecutive abstract openers",
                    raw_para[:120],
                    "换成一个具体读者场景、一个真实动作或一个短问题开段，不要连续用抽象判断推进。",
                )
            )
        previous_abstract = is_abstract

        if check_paragraph:
            sentence_count = count_sentences(masked_para)
            if sentence_count > max_sentences:
                issues.append(
                    Issue(
                        file_str,
                        start_line,
                        "warn",
                        "paragraph_rhythm",
                        f"paragraph too long: {sentence_count} sentences (max {max_sentences})",
                        raw_para[:120],
                        suggestion_for_rule("paragraph too long"),
                    )
                )

    # 6. Recent cross-article skeleton reuse check.
    skeleton_map = dict(SKELETON_PATTERNS)
    masked_recent: dict[Path, str] = {
        r_path: mask_markdown(r_text)[0] for r_path, r_text in recent_texts.items()
    }
    target_skeletons = {
        label for label, pattern in SKELETON_PATTERNS if pattern.search(masked_text)
    }
    for label in sorted(target_skeletons):
        pattern = skeleton_map[label]
        recent_hits = [r_path for r_path, r_masked in masked_recent.items() if pattern.search(r_masked)]
        if recent_hits:
            first_match = pattern.search(masked_text)
            if first_match:
                recent_list = ", ".join(display_path(hit) for hit in recent_hits[:3])
                issues.append(
                    Issue(
                        file_str,
                        line_number(text, first_match.start()),
                        "warn",
                        "recent_reuse",
                        f"recent skeleton reused: {label}",
                        f"{compact_snippet(text, first_match.start(), first_match.end())} | recent: {recent_list}",
                        suggestion_for_rule(label),
                    )
                )

    issues.sort(key=lambda item: (item.line, 0 if item.severity == "fail" else 1, item.rule))
    return issues


def collect_recent(paths: list[Path], target_paths: set[Path], count: int) -> dict[Path, str]:
    if count <= 0:
        return {}

    candidates = []
    for path in paths:
        try:
            resolved = path.resolve()
        except FileNotFoundError:
            continue
        if resolved in target_paths or not path.is_file():
            continue
        candidates.append(path)

    candidates = sorted(candidates, key=lambda p: str(p))[-count:]
    recent_texts: dict[Path, str] = {}
    for path in candidates:
        try:
            recent_texts[path] = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            recent_texts[path] = path.read_text(encoding="utf-8", errors="ignore")
    return recent_texts


def display_path(path: Path) -> str:
    parent = path.parent.name
    if re.match(r"20\d{2}-\d{2}-\d{2}", parent):
        return f"{parent}/{path.name}"
    return path.name


def expand_recent_globs(patterns: list[str]) -> list[Path]:
    paths: list[Path] = []
    for pattern in patterns:
        paths.extend(Path(p) for p in glob.glob(pattern, recursive=True))
    return paths


def print_report(issues: list[Issue], recent_count: int) -> None:
    if not issues:
        print(f"style_guard: OK (checked with recent_count={recent_count})")
        return

    fail_count = sum(1 for issue in issues if issue.severity == "fail")
    warn_count = sum(1 for issue in issues if issue.severity == "warn")
    print(f"style_guard: {fail_count} fail, {warn_count} warn")
    for issue in issues:
        print(f"{issue.file}:{issue.line}: [{issue.severity}] {issue.rule}")
        print(f"  {issue.snippet}")
        print(f"  rewrite: {issue.suggestion}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Scan Chinese Markdown drafts for AI phrasing, punctuation redlines, and paragraph rhythm."
    )
    parser.add_argument("targets", nargs="+", help="Markdown files to scan.")
    parser.add_argument("--recent-glob", action="append", default=[], help="Glob for recent files to compare against.")
    parser.add_argument("--recent-count", type=int, default=7, help="Number of recent files to compare.")
    parser.add_argument("--warnings-as-failures", action="store_true", help="Return exit code 1 when warnings exist.")
    parser.add_argument("--no-punctuation-check", action="store_true", help="Disable punctuation redline checks.")
    parser.add_argument("--no-paragraph-check", action="store_true", help="Disable >N sentences paragraph rhythm check.")
    parser.add_argument(
        "--max-sentences-per-paragraph",
        type=int,
        default=4,
        help="Maximum sentences allowed per body paragraph before warning (default: 4).",
    )
    parser.add_argument(
        "--ellipsis-warn-threshold",
        type=int,
        default=2,
        help="Minimum occurrences of …… in a file to trigger a warning (default: 2).",
    )
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON report.")
    args = parser.parse_args()

    targets = [Path(target) for target in args.targets]
    missing = [str(path) for path in targets if not path.exists()]
    if missing:
        if args.json:
            print(
                json.dumps(
                    {"ok": False, "error": "missing target(s)", "missing": missing},
                    ensure_ascii=False,
                    indent=2,
                )
            )
        else:
            print("style_guard: missing target(s): " + ", ".join(missing), file=sys.stderr)
        return 2

    target_resolved = {path.resolve() for path in targets}
    recent_paths = expand_recent_globs(args.recent_glob)
    recent_texts = collect_recent(recent_paths, target_resolved, args.recent_count)

    all_issues: list[Issue] = []
    for path in targets:
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            text = path.read_text(encoding="utf-8", errors="ignore")
        all_issues.extend(
            scan_text(
                path,
                text,
                recent_texts,
                check_punctuation=not args.no_punctuation_check,
                check_paragraph=not args.no_paragraph_check,
                max_sentences=args.max_sentences_per_paragraph,
                ellipsis_warn_threshold=args.ellipsis_warn_threshold,
            )
        )

    fail_count = sum(1 for issue in all_issues if issue.severity == "fail")
    warn_count = sum(1 for issue in all_issues if issue.severity == "warn")
    failed = fail_count > 0 or (args.warnings_as_failures and warn_count > 0)

    if args.json:
        payload = {
            "ok": not failed,
            "summary": {
                "files": len(targets),
                "fail": fail_count,
                "warn": warn_count,
                "recent_count": len(recent_texts),
            },
            "issues": [asdict(issue) for issue in all_issues],
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
    else:
        print_report(all_issues, len(recent_texts))

    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
