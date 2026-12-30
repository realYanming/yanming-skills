#!/usr/bin/env python3
"""Validate a one-page MVP product spec Markdown file for completeness.

Zero third-party dependencies (Python 3 standard library only).
Checks required sections, core edge states (Empty/Loading/Error), and unfilled placeholders.
Supports human-readable output (default) and structured JSON (--json).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path


HEADING_RE = re.compile(r"^(#{1,6})\s+(.+?)\s*$")
FENCE_RE = re.compile(r"^\s*(`{3,}|~{3,})")

REQUIRED_SECTIONS = [
    {
        "id": "problem_and_user",
        "label": "问题与用户",
        "patterns": [
            re.compile(r"问题与用户|痛点与用户|用户与问题|核心痛点|目标用户|problem\s*(?:&|and)\s*user", re.I),
        ],
        "hint": "补充「## 1. 问题与用户」章节，写清单一目标用户、单一核心痛点与 3 到 5 步最短主路径。",
    },
    {
        "id": "mvp_must",
        "label": "MVP 必做范围",
        "patterns": [
            re.compile(r"mvp.*(?:必做|范围|must)|必做范围|\bmust\b.*范围|mvp\s*scope", re.I),
        ],
        "hint": "补充「## 2. MVP 必做范围（Must）」章节，列出删掉就无法完成主路径的最小集合（建议 ≤ 5 条）。",
    },
    {
        "id": "non_goals",
        "label": "明确不做 / Non-Goals",
        "patterns": [
            re.compile(r"明确不做|不做范围|non[\s-]*goals?|never\s*/\s*non", re.I),
        ],
        "hint": "补充「## 3. 明确不做 / Non-Goals」章节，明确写出本版主动放弃的功能，防止开发膨胀。",
    },
    {
        "id": "state_machine",
        "label": "核心状态机",
        "patterns": [
            re.compile(r"核心状态机|状态机|非理想路径|边界态|state\s*machine|edge\s*states?", re.I),
        ],
        "hint": "补充「## 4. 核心状态机」章节，至少明确定义空态、加载与超时态、报错态的触发条件与恢复动作。",
    },
    {
        "id": "acceptance_criteria",
        "label": "验收标准",
        "patterns": [
            re.compile(r"验收标准|验收清单|acceptance\s*criteria|definition\s*of\s*done", re.I),
        ],
        "hint": "补充「## 6. 验收标准」章节，列出二元可测的通过条件。",
    },
]

CORE_STATES = [
    {
        "id": "empty",
        "label": "空态 (Empty)",
        "pattern": re.compile(r"空态|空状态|首次打开|0\s*条数据|\bempty\b", re.I),
        "hint": "在核心状态机中补充「Empty（空态）」：说明首次打开或无数据时的提示与主引导动作。",
    },
    {
        "id": "loading",
        "label": "加载态 (Loading)",
        "pattern": re.compile(r"加载态|加载中|加载与超时|骨架屏|\bloading\b", re.I),
        "hint": "在核心状态机中补充「Loading（加载态）」：说明耗时反馈、防重复点击与超时重试策略。",
    },
    {
        "id": "error",
        "label": "报错态 (Error)",
        "pattern": re.compile(r"报错态|错误态|失败态|断网|接口错|接口失败|\berror\b", re.I),
        "hint": "在核心状态机中补充「Error（报错态）」：说明人话报错、保留用户输入与可执行重试动作。",
    },
]

EXTENDED_STATES = [
    ("boundary", "边界数据 (Boundary)", re.compile(r"边界数据|极长文本|大数据量|\bboundary\b", re.I)),
    ("permissions", "权限拒绝 (Permissions)", re.compile(r"权限拒绝|权限被拒|\bpermissions?\b", re.I)),
    ("offline_storage", "离线与限额 (Offline/Storage)", re.compile(r"离线与限额|存储限额|离线|\boffline\b|\bstorage\b", re.I)),
    ("undo_recovery", "误操作恢复 (Undo/Recovery)", re.compile(r"误操作恢复|撤销|\bundo\b|\brecovery\b", re.I)),
]

PLACEHOLDER_PATTERNS = [
    ("Chinese placeholder [待补充/待填写/待定]", re.compile(r"\[(?:待补充|待填写|待定|待确认)[^\]]*\]")),
    ("Unfilled Chinese marker 待补充/待填写", re.compile(r"(?:待补充|待填写)")),
    ("ASCII placeholder TBD/TODO/FIXME/XXX", re.compile(r"\b(?:TBD|TODO|FIXME|XXX)\b", re.I)),
    ("Angle bracket placeholder <产品名称/待填>", re.compile(r"<(?:产品名称|待填[^>]*)>")),
]


@dataclass
class SectionMatch:
    id: str
    label: str
    found: bool
    has_content: bool
    heading: str | None
    line: int | None


@dataclass
class PlaceholderHit:
    line: int
    rule: str
    snippet: str


def strip_fenced_blocks(lines: list[str]) -> list[tuple[int, str]]:
    """Return (1-based line number, line text) excluding fenced code blocks."""
    kept: list[tuple[int, str]] = []
    in_fence = False
    fence_char = ""
    fence_len = 0

    for lineno, line in enumerate(lines, start=1):
        match = FENCE_RE.match(line)
        if not in_fence:
            if match:
                marker = match.group(1)
                in_fence = True
                fence_char = marker[0]
                fence_len = len(marker)
            else:
                kept.append((lineno, line))
        else:
            if match:
                marker = match.group(1)
                if marker[0] == fence_char and len(marker) >= fence_len and line.strip() == marker:
                    in_fence = False
    return kept


def parse_sections(visible_lines: list[tuple[int, str]]) -> list[dict]:
    """Parse Markdown headings and collect body text under each heading."""
    headings: list[dict] = []
    for idx, (lineno, line) in enumerate(visible_lines):
        match = HEADING_RE.match(line)
        if match:
            headings.append(
                {
                    "level": len(match.group(1)),
                    "title": match.group(2).strip(),
                    "line": lineno,
                    "start_idx": idx,
                }
            )

    sections: list[dict] = []
    for i, item in enumerate(headings):
        start_idx = item["start_idx"] + 1
        end_idx = len(visible_lines)
        for j in range(i + 1, len(headings)):
            if headings[j]["level"] <= item["level"]:
                end_idx = headings[j]["start_idx"]
                break
        body_lines = [visible_lines[k][1] for k in range(start_idx, end_idx)]
        non_empty = [
            ln.strip()
            for ln in body_lines
            if ln.strip() and not ln.strip().startswith("#") and not re.match(r"^[-*_]{3,}$", ln.strip())
        ]
        sections.append(
            {
                "level": item["level"],
                "title": item["title"],
                "line": item["line"],
                "body": "\n".join(body_lines),
                "has_content": len(non_empty) > 0,
            }
        )
    return sections


def has_substantive_state_row(text: str, pattern: re.Pattern[str]) -> bool:
    """Confirm the state keyword appears on a line with substantive description."""
    for line in text.splitlines():
        if not pattern.search(line):
            continue
        stripped = line.strip()
        if not stripped:
            continue
        # If it is a Markdown table row, verify at least one other cell has content.
        if "|" in stripped:
            cells = [c.strip() for c in stripped.strip("|").split("|")]
            non_empty_cells = [c for c in cells if c and not re.match(r"^:?-{2,}:?$", c)]
            if len(non_empty_cells) >= 2:
                return True
        else:
            # Prose or bullet item: ensure it is not just a bare label.
            cleaned = pattern.sub("", stripped)
            cleaned = re.sub(r"[\s\-*•:|（）()\[\]#0-9.]+", "", cleaned)
            if len(cleaned) >= 4:
                return True
    return False


def validate_spec(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    raw_lines = text.splitlines()
    visible_lines = strip_fenced_blocks(raw_lines)
    sections = parse_sections(visible_lines)

    section_results: list[SectionMatch] = []
    missing_sections: list[dict] = []
    empty_sections: list[dict] = []
    hints: list[str] = []
    state_section_body = ""

    for req in REQUIRED_SECTIONS:
        matched = None
        for sec in sections:
            if any(pat.search(sec["title"]) for pat in req["patterns"]):
                matched = sec
                break
        if matched is None:
            section_results.append(SectionMatch(req["id"], req["label"], False, False, None, None))
            missing_sections.append({"id": req["id"], "label": req["label"], "hint": req["hint"]})
            hints.append(req["hint"])
        else:
            section_results.append(
                SectionMatch(req["id"], req["label"], True, matched["has_content"], matched["title"], matched["line"])
            )
            if not matched["has_content"]:
                empty_sections.append({"id": req["id"], "label": req["label"], "line": matched["line"]})
                hints.append(f"「{matched['title']}」（第 {matched['line']} 行）仅有标题无正文内容，请补齐具体定义。")
            if req["id"] == "state_machine":
                state_section_body = matched["body"]

    # Check states inside the state_machine section if available; otherwise fallback to whole doc.
    state_search_text = state_section_body if state_section_body.strip() else "\n".join(ln for _, ln in visible_lines)

    missing_states: list[dict] = []
    core_state_coverage: dict[str, bool] = {}
    for st in CORE_STATES:
        covered = has_substantive_state_row(state_search_text, st["pattern"])
        core_state_coverage[st["id"]] = covered
        if not covered:
            missing_states.append({"id": st["id"], "label": st["label"], "hint": st["hint"]})
            hints.append(st["hint"])

    extended_state_coverage: dict[str, bool] = {}
    for st_id, _label, pattern in EXTENDED_STATES:
        extended_state_coverage[st_id] = has_substantive_state_row(state_search_text, pattern)

    # Check for residual unfilled placeholders (ignoring inline code spans).
    placeholders: list[PlaceholderHit] = []
    inline_code_re = re.compile(r"`[^`\n]+`")
    for lineno, line in visible_lines:
        clean_line = inline_code_re.sub("", line)
        for rule, pat in PLACEHOLDER_PATTERNS:
            for match in pat.finditer(clean_line):
                snippet = line.strip()[:100]
                placeholders.append(PlaceholderHit(lineno, rule, snippet))
                break

    if placeholders:
        hints.append(f"发现 {len(placeholders)} 处未填写占位符（如 [待补充] / TBD / TODO），请全部替换成明确可执行内容。")

    ok = (
        len(missing_sections) == 0
        and len(empty_sections) == 0
        and len(missing_states) == 0
        and len(placeholders) == 0
    )

    return {
        "ok": ok,
        "file": str(path),
        "sections": [asdict(item) for item in section_results],
        "missing_sections": missing_sections,
        "empty_sections": empty_sections,
        "core_state_coverage": core_state_coverage,
        "extended_state_coverage": extended_state_coverage,
        "missing_states": missing_states,
        "placeholders": [asdict(item) for item in placeholders],
        "hints": hints,
    }


def print_human_report(result: dict) -> None:
    ext_covered = sum(1 for v in result["extended_state_coverage"].values() if v)
    ext_total = len(result["extended_state_coverage"])
    core_covered = sum(1 for v in result["core_state_coverage"].values() if v)
    core_total = len(result["core_state_coverage"])

    if result["ok"]:
        print(
            f"validate_spec: PASS ({result['file']}) | "
            f"sections=5/5 | core_states={core_covered}/{core_total} | "
            f"extended_states={ext_covered}/{ext_total} | placeholders=0"
        )
        return

    print(f"validate_spec: FAIL ({result['file']})")
    if result["missing_sections"]:
        print("\n[缺失必需章节]")
        for item in result["missing_sections"]:
            print(f"  - {item['label']}")
    if result["empty_sections"]:
        print("\n[章节无正文内容]")
        for item in result["empty_sections"]:
            print(f"  - {item['label']} (line {item['line']})")
    if result["missing_states"]:
        print("\n[缺失核心状态定义]")
        for item in result["missing_states"]:
            print(f"  - {item['label']}")
    if result["placeholders"]:
        print("\n[残留未填写占位符]")
        for hit in result["placeholders"]:
            print(f"  - line {hit['line']}: {hit['rule']} -> {hit['snippet']}")
    if result["hints"]:
        print("\n[修复建议]")
        for idx, hint in enumerate(result["hints"], start=1):
            print(f"  {idx}. {hint}")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Validate a one-page MVP product spec Markdown file for required sections, core edge states, and unfilled placeholders."
    )
    parser.add_argument("spec_file", help="Path to the Markdown spec file to validate.")
    parser.add_argument("--json", action="store_true", help="Emit machine-readable JSON report.")
    args = parser.parse_args()

    path = Path(args.spec_file)
    if not path.is_file():
        if args.json:
            print(json.dumps({"ok": False, "error": "file not found", "file": str(path)}, ensure_ascii=False, indent=2))
        else:
            print(f"validate_spec: file not found: {path}", file=sys.stderr)
        return 2

    result = validate_spec(path)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_human_report(result)

    return 0 if result["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
