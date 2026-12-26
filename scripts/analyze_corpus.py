#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 SleepyLGod and contributors
# SPDX-License-Identifier: LicenseRef-MITNC-1.0
"""Local corpus linguistic & style analyzer for user-supplied novel texts.

Reads plain-text chapter files from a local directory (such as `.local/.../reader/`
or any user-prepared directory of `.txt` files) and prints sentence rhythm,
dialogue ratio, four-character clause density, and vocabulary comparison stats.
Never modifies input files and requires only the Python standard library.
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import statistics
from collections import Counter
from typing import Any

HANZI_RE = re.compile(r"[\u4e00-\u9fff]")
QUOTE_RE = re.compile(r"“([^”]*?)”")
SENT_SPLIT_RE = re.compile(r"[。！？!?]+")
CLAUSE_SPLIT_RE = re.compile(r"[，、。！？；：,!?;:]+")
FOUR_CHAR_RE = re.compile(r"^[\u4e00-\u9fff]{4}$")
PARA_PREFIX_RE = re.compile(r"^\[P\d+\]\s*")

# Verified chapter layout for this edition: P0001 is the number, P0002 the subtitle.
TWO_LINE_TITLE_OPF = "1b4c48f80773541270cd85befc59bd7c99900dc614cccfa2c3fa0cc6a95672fb"

AI_CLICHE_BLACKLIST = [
    "眼神微微一暗", "眸光", "眼眸", "瞳孔骤缩", "唇角勾起", "嘴角勾起",
    "嘴角微扬", "一抹冷笑", "一抹嘲讽", "掠过一丝", "泛起一丝", "威压",
    "空气仿佛", "时间仿佛", "骨节泛白", "难以言喻", "五味杂陈",
    "不仅意味着", "剑眉星目", "饶有兴致", "不屑地", "哼道：",
]

JINYONG_MARKERS = [
    "原来", "只见", "登时", "当下", "忽听", "果然", "便即", "片刻",
    "那知", "不料", "兀自", "良久", "心想", "心道", "道：", "说道：",
    "笑道：", "喝道：", "一怔", "一呆", "哼了一声", "点了点头",
]

CLASSICAL_MARKERS = [
    "甚是", "颇为", "殊", "岂", "竟", "遂", "乃", "颇", "甚",
    "倏", "蓦地", "兀自", "犹自", "实则", "岂知", "良久", "须臾",
]

COLLOQUIAL_MARKERS = [
    "咱们", "老子", "妈的", "辣块妈妈", "他妈的", "乖乖", "家伙",
    "玩意儿", "什么", "怎么", "干么", "干吗", "胡说八道", "瞧", "罢了",
]


def count_hanzi(text: str) -> int:
    """Return the count of CJK unified ideographs in text."""
    return len(HANZI_RE.findall(text))


def load_paragraphs_from_dir(
    input_dir: pathlib.Path,
    source_json: pathlib.Path | None = None,
    *,
    json_out: pathlib.Path | None = None,
) -> tuple[int, list[str]]:
    """Load body paragraphs from `.txt` files in input_dir.

    A supplied manifest requires all its 第...回 chapters. Reject report paths
    that refer to an input, including aliases through hard links or symlinks.
    """
    selected_files: dict[pathlib.Path, str] = {}
    numbered_reader = False
    if source_json is not None:
        meta = json.loads(source_json.read_text(encoding="utf-8"))
        numbered_reader = meta.get("collection_opf_sha256") == TWO_LINE_TITLE_OPF
        coverage = meta.get("coverage") or meta.get("files") or []
        for item in coverage:
            title = str(item.get("title", ""))
            part = str(item.get("part", ""))
            if re.search(r"第[一二三四五六七八九十百零两\d]+回", title):
                fp = input_dir / f"{part}.txt"
                if not fp.is_file():
                    raise FileNotFoundError(f"Missing chapter {title} from {source_json}: {fp}")
                selected_files[fp] = title
    else:
        selected_files = dict.fromkeys(sorted(input_dir.glob("*.txt")), "")

    if not selected_files:
        raise FileNotFoundError(f"No readable .txt chapter files found in {input_dir}")

    if json_out is not None:
        report = json_out.resolve()
        inputs = list(selected_files)
        if source_json is not None:
            inputs.append(source_json)
        if report.exists() and any(report.samefile(path) for path in inputs):
            raise ValueError(f"Report would overwrite an input file: {json_out}")

    paragraphs: list[str] = []
    for fp, title in selected_files.items():
        raw = fp.read_text(encoding="utf-8-sig").strip()
        # A numbered paragraph can contain line breaks or a U+001D control.
        if PARA_PREFIX_RE.match(raw):
            lines = re.split(r"\n(?=[ \t]*\[P\d+\])", raw)
        else:
            lines = raw.split("\n")
        lines = [s.strip() for s in lines if s.strip()]
        texts = [PARA_PREFIX_RE.sub("", line).strip() for line in lines]
        start = 0
        if texts and re.fullmatch(r"第[一二三四五六七八九十百零两\d]+[回章节]", texts[0]):
            start = 1
            if len(texts) > 1 and (
                title == f"{texts[0]} {texts[1]}"
                or (
                    numbered_reader
                    and title == texts[0]
                    and lines[0].startswith("[P0001]")
                    and lines[1].startswith("[P0002]")
                )
            ):
                start = 2
        elif texts and title and texts[0] == title:
            start = 1
        body = texts[start:]
        if title and not any(HANZI_RE.search(text) for text in body):
            raise ValueError(f"No Chinese body text for chapter {title}: {fp}")
        paragraphs.extend(text for text in body if text)

    return len(selected_files), paragraphs


def analyze_texts(name: str, n_files: int, paras: list[str]) -> dict[str, Any]:
    """Compute rhythm, dialogue, and lexical frequency metrics for a novel corpus."""
    full_text = "\n".join(paras)
    total_hanzi = count_hanzi(full_text)
    if total_hanzi == 0:
        raise ValueError(f"Corpus '{name}' contains zero CJK characters")

    quoted_hanzi = sum(count_hanzi(m.group(1)) for m in QUOTE_RE.finditer(full_text))
    para_lens = [count_hanzi(p) for p in paras if count_hanzi(p) > 0]

    sent_lens: list[int] = []
    clause_lens: list[int] = []
    four_char_clauses = 0
    total_clauses = 0

    for p in paras:
        for sent in SENT_SPLIT_RE.split(p):
            hl = count_hanzi(sent)
            if hl > 0:
                sent_lens.append(hl)
        for cl in CLAUSE_SPLIT_RE.split(p):
            clean = re.sub(r"[“”‘’「」『』（）()《》〈〉—…·\s]", "", cl)
            hl = count_hanzi(clean)
            if hl > 0:
                clause_lens.append(hl)
                total_clauses += 1
                if FOUR_CHAR_RE.match(clean):
                    four_char_clauses += 1

    classical_hits = sum(full_text.count(t) for t in CLASSICAL_MARKERS)
    colloquial_hits = sum(full_text.count(t) for t in COLLOQUIAL_MARKERS)
    n_paras = len(para_lens)
    para_buckets = {
        "le40": round(sum(1 for x in para_lens if x <= 40) * 100 / n_paras, 1),
        "41_80": round(sum(1 for x in para_lens if 41 <= x <= 80) * 100 / n_paras, 1),
        "81_160": round(sum(1 for x in para_lens if 81 <= x <= 160) * 100 / n_paras, 1),
        "gt160": round(sum(1 for x in para_lens if x > 160) * 100 / n_paras, 1),
        "ge81": round(sum(1 for x in para_lens if x >= 81) * 100 / n_paras, 1),
    }

    return {
        "name": name,
        "files": n_files,
        "paragraphs": n_paras,
        "total_hanzi": total_hanzi,
        "avg_para_hanzi": round(statistics.mean(para_lens), 1),
        "para_len_buckets_pct": para_buckets,
        "dialogue_pct": round(quoted_hanzi * 100 / total_hanzi, 1),
        "avg_sent_hanzi": round(statistics.mean(sent_lens), 1),
        "med_sent_hanzi": round(statistics.median(sent_lens), 1),
        "short_sent_le15_pct": round(
            sum(1 for x in sent_lens if x <= 15) * 100 / len(sent_lens), 1
        ),
        "avg_clause_hanzi": round(statistics.mean(clause_lens), 2),
        "four_char_clause_pct": round(four_char_clauses * 100 / total_clauses, 2),
        "classical_per_10k": round(classical_hits * 10000 / total_hanzi, 1),
        "colloquial_per_10k": round(colloquial_hits * 10000 / total_hanzi, 1),
        "ai_cliche_hits": {t: full_text.count(t) for t in AI_CLICHE_BLACKLIST if full_text.count(t) > 0},
        "jinyong_marker_per_10k": {
            t: round(full_text.count(t) * 10000 / total_hanzi, 2)
            for t in JINYONG_MARKERS
        },
        "metric_notes": {
            "ai_cliche_hits": "Literal matches in an editorial list, not evidence of AI authorship.",
            "dialogue_pct": "Approximate: counts all text inside “...”, which may include quoted inner thoughts.",
            "four_char_clause_pct": "Approximate: counts comma/period-delimited 4-Hanzi clauses, not strictly literary idioms.",
            "classical_and_colloquial_per_10k": "Approximate: computed from a fixed small marker list for rough cross-book comparison only.",
        },
    }


def main() -> None:
    """CLI entrypoint for analyzing a local directory of plain-text novel chapters."""
    parser = argparse.ArgumentParser(
        description="Analyze Chinese fiction style & rhythm metrics from local plain-text files."
    )
    parser.add_argument(
        "--dir",
        required=True,
        type=pathlib.Path,
        help="Path to local directory containing .txt chapter files (e.g. .local/mybook/reader)",
    )
    parser.add_argument(
        "--name",
        default="local-corpus",
        help="Display label for this book/corpus",
    )
    parser.add_argument(
        "--source-json",
        type=pathlib.Path,
        default=None,
        help="Use all 第...回 chapters in this manifest (missing chapters are an error)",
    )
    parser.add_argument(
        "--json-out",
        type=pathlib.Path,
        default=None,
        help="Save full metrics as JSON to a path distinct from the inputs",
    )
    args = parser.parse_args()

    try:
        n_files, paras = load_paragraphs_from_dir(
            args.dir, args.source_json, json_out=args.json_out
        )
        stats = analyze_texts(args.name, n_files, paras)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))

    print(f"=== {stats['name']} ({stats['files']} 文件, {stats['total_hanzi']:,} 纯汉字) ===")
    buckets = stats["para_len_buckets_pct"]
    print(
        f"均段字数: {stats['avg_para_hanzi']} "
        f"(<=40字:{buckets['le40']}% / 41-80:{buckets['41_80']}% / "
        f"81-160:{buckets['81_160']}% / >160:{buckets['gt160']}%, >=81字:{buckets['ge81']}%) | "
        f"引号内汉字占比: {stats['dialogue_pct']}%"
    )
    print(
        f"均句字数: {stats['avg_sent_hanzi']} (中位 {stats['med_sent_hanzi']}) | "
        f"短句(<=15字): {stats['short_sent_le15_pct']}%"
    )
    print(
        f"均分句字数: {stats['avg_clause_hanzi']} | 四字分句占比: {stats['four_char_clause_pct']}% | "
        f"浅文言/万字: {stats['classical_per_10k']} | 口语/万字: {stats['colloquial_per_10k']}"
    )
    print("编辑候选词命中（仅统计字串）:", stats["ai_cliche_hits"] or "0 次（全部为 0）")
    top_markers = Counter(stats["jinyong_marker_per_10k"]).most_common(10)
    print(
        "高频骨架词(/万字): "
        + "、".join(f"{k}({v})" for k, v in top_markers)
    )
    print(
        "口径说明: 引号占比含引号内心理独白；四字格按 4 汉字分句近似统计；浅文言/口语为固定标记词近似估算，仅供横向参考。"
    )

    if args.json_out is not None:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(
            json.dumps(stats, ensure_ascii=False, indent=2), encoding="utf-8"
        )
        print(f"已保存 JSON 报告至: {args.json_out}")


if __name__ == "__main__":
    main()
