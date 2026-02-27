#!/usr/bin/env python3
from __future__ import annotations

import csv
import json
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Tuple


PROJECT_ROOT = Path(__file__).resolve().parents[2]
ANALYSIS_DIR = PROJECT_ROOT / "memory-bank" / "analysis"
RAW_DIR = PROJECT_ROOT / "memory-bank" / "raw"
PARSED_DIR = PROJECT_ROOT / "memory-bank" / "parsed"

INPUT_ROWS = ANALYSIS_DIR / "trips-by-boat-row-candidates-reconciled.json"
INPUT_STAGE1 = PARSED_DIR / "stage1-delfinadap-51.tsv"
OUTPUT_TSV = ANALYSIS_DIR / "open-boat-candidate-ranking.tsv"
OUTPUT_MD = ANALYSIS_DIR / "open-boat-candidate-ranking.md"

CORPUS_FILES = [
    RAW_DIR / "google-doc-main.txt",
    RAW_DIR / "google-doc-main-latest.txt",
    RAW_DIR / "mrbeast_files_fulltext.txt",
    RAW_DIR / "delfinadap-locations-latest.md",
    RAW_DIR / "delfinadap-beast-travel-latest.md",
    RAW_DIR / "delfinadap-all.html",
    RAW_DIR / "delfinadap-beast-travel.html",
    RAW_DIR / "delfinadap-locations.html",
    PARSED_DIR / "stage1-delfinadap-51.tsv",
    PARSED_DIR / "stage2-delfinadap-locations.tsv",
]

CONFIDENCE_RANK = {
    "Confirmed": 4,
    "Probable": 3,
    "Candidate": 2,
    "Unconfirmed": 1,
    "Unknown": 0,
}

WS_RE = re.compile(r"\s+")


def norm_ascii(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = text.upper()
    text = re.sub(r"[^A-Z0-9 ]+", " ", text)
    text = WS_RE.sub(" ", text).strip()
    return text


def load_corpus() -> str:
    chunks: List[str] = []
    for path in CORPUS_FILES:
        if path.exists():
            chunks.append(norm_ascii(path.read_text(encoding="utf-8", errors="ignore")))
    return " ".join(chunks)


def load_stage1_roots() -> set:
    roots = set()
    with INPUT_STAGE1.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            loc = norm_ascii(row.get("location", ""))
            if not loc or loc.startswith(" "):
                continue
            if "???" in loc:
                continue
            first = loc.split(" ")[0]
            if first:
                roots.add(first)
    return roots


@dataclass
class RankedCandidate:
    line: int
    group_lengths: str
    icon: str
    required_letter: str
    phrase: str
    confidence: str
    source: str
    score: int
    confidence_score: int
    stage1_root_hit: int
    exact_count: int
    root_count: int
    second_count: int


def score_candidate(
    line: int,
    group_lengths: str,
    icon: str,
    required_letter: str,
    candidate: Dict[str, str],
    corpus: str,
    stage1_roots: set,
) -> RankedCandidate:
    phrase = norm_ascii(candidate.get("phrase", ""))
    words = phrase.split(" ")
    root = words[0] if words else ""
    second = words[1] if len(words) > 1 else ""

    confidence = candidate.get("confidence", "Unknown") or "Unknown"
    confidence_score = CONFIDENCE_RANK.get(confidence, 0)
    exact_count = corpus.count(phrase) if phrase else 0
    root_count = corpus.count(root) if root else 0
    second_count = corpus.count(second) if second else 0
    stage1_root_hit = 1 if root in stage1_roots else 0

    # Conservative weighting: source confidence + direct corpus mentions.
    score = (
        confidence_score * 100
        + stage1_root_hit * 50
        + min(exact_count, 5) * 20
        + min(root_count, 20)
    )

    return RankedCandidate(
        line=line,
        group_lengths=group_lengths,
        icon=icon,
        required_letter=required_letter,
        phrase=phrase,
        confidence=confidence,
        source=candidate.get("source", ""),
        score=score,
        confidence_score=confidence_score,
        stage1_root_hit=stage1_root_hit,
        exact_count=exact_count,
        root_count=root_count,
        second_count=second_count,
    )


def rank_rows(rows: List[dict], corpus: str, stage1_roots: set) -> List[RankedCandidate]:
    ranked: List[RankedCandidate] = []
    for row in rows:
        if row.get("mode") != "boat":
            continue
        if row.get("selection_status") != "multi":
            continue
        for candidate in row.get("candidates", []):
            ranked.append(
                score_candidate(
                    int(row["line"]),
                    str(row["group_lengths"]),
                    str(row["icon"]),
                    str(row["required_letter"]),
                    candidate,
                    corpus,
                    stage1_roots,
                )
            )
    ranked.sort(
        key=lambda r: (
            r.line,
            -r.score,
            -r.confidence_score,
            -r.stage1_root_hit,
            -r.exact_count,
            -r.root_count,
            r.phrase,
        )
    )
    return ranked


def write_outputs(ranked: List[RankedCandidate]) -> None:
    with OUTPUT_TSV.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerow(
            [
                "line",
                "group_lengths",
                "icon",
                "required_letter",
                "rank_in_line",
                "score",
                "phrase",
                "source",
                "confidence",
                "stage1_root_hit",
                "exact_count",
                "root_count",
                "second_count",
            ]
        )
        current_line = None
        rank = 0
        for row in ranked:
            if current_line != row.line:
                current_line = row.line
                rank = 1
            else:
                rank += 1
            writer.writerow(
                [
                    row.line,
                    row.group_lengths,
                    row.icon,
                    row.required_letter,
                    rank,
                    row.score,
                    row.phrase,
                    row.source,
                    row.confidence,
                    row.stage1_root_hit,
                    row.exact_count,
                    row.root_count,
                    row.second_count,
                ]
            )

    by_line: Dict[int, List[RankedCandidate]] = {}
    for row in ranked:
        by_line.setdefault(row.line, []).append(row)

    lines = [
        "# Open Boat Candidate Ranking",
        "",
        f"Generated from: `{INPUT_ROWS.as_posix()}`",
        f"Output TSV: `{OUTPUT_TSV.as_posix()}`",
        "",
        "Scoring combines confidence rank, Stage 1 root overlap, and clue-corpus mention counts.",
        "",
    ]

    for line in sorted(by_line):
        cands = by_line[line]
        top = cands[0]
        lines.append(f"## Line {line}")
        lines.append("")
        lines.append(
            f"- Top-ranked: `{top.phrase}` (score={top.score}, confidence={top.confidence}, stage1_root_hit={top.stage1_root_hit}, root_count={top.root_count})"
        )
        lines.append("- Full ranking:")
        for idx, c in enumerate(cands, start=1):
            lines.append(
                f"  - {idx}. `{c.phrase}` | score={c.score} | conf={c.confidence} | stage1_root_hit={c.stage1_root_hit} | root_count={c.root_count}"
            )
        lines.append("")

    OUTPUT_MD.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def main() -> None:
    rows = json.loads(INPUT_ROWS.read_text(encoding="utf-8"))
    corpus = load_corpus()
    stage1_roots = load_stage1_roots()
    ranked = rank_rows(rows, corpus, stage1_roots)
    write_outputs(ranked)
    print(f"ranked_candidates={len(ranked)}")
    print(f"lines={len(set(r.line for r in ranked))}")
    print(f"tsv={OUTPUT_TSV.as_posix()}")
    print(f"md={OUTPUT_MD.as_posix()}")


if __name__ == "__main__":
    main()
