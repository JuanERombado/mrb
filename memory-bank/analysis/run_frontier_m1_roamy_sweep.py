#!/usr/bin/env python3
from __future__ import annotations

import csv
import re
import unicodedata
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Sequence, Tuple


PROJECT_ROOT = Path(__file__).resolve().parents[2]
ANALYSIS_DIR = PROJECT_ROOT / "memory-bank" / "analysis"
PARSED_DIR = PROJECT_ROOT / "memory-bank" / "parsed"

INPUT_PAIRS = ANALYSIS_DIR / "stage1-answer-pairs-m1.tsv"
INPUT_ROAMY = PARSED_DIR / "stage2-delfinadap-locations.tsv"
INPUT_ROWS = ANALYSIS_DIR / "trips-by-boat-row-candidates-reconciled.tsv"

OUTPUT_SWEEP_TSV = ANALYSIS_DIR / "frontier-m1-roamy-operator-sweep.tsv"
OUTPUT_SWEEP_MD = ANALYSIS_DIR / "frontier-m1-roamy-operator-sweep.md"
OUTPUT_INDEX_MAP_TSV = ANALYSIS_DIR / "frontier-roamy-index-map.tsv"
OUTPUT_INDEX_MAP_MODE_ORDER_TSV = ANALYSIS_DIR / "frontier-roamy-index-map-mode-order.tsv"

WS_RE = re.compile(r"\s+")
NON_ALNUM_RE = re.compile(r"[^A-Z0-9 ]+")

ANCHORS = [
    "JIMMY",
    "VAULT",
    "START",
    "STAGE",
    "PAIR",
    "ROAMY",
    "RESULT",
    "FIRST",
    "LAST",
    "PART",
    "MILLION",
    "BEAST",
    "CODE",
]


@dataclass(frozen=True)
class PairRow:
    pair_id: int
    left: str
    right: str
    left_known: bool
    right_known: bool

    @property
    def unknown_sides(self) -> int:
        return int(not self.left_known) + int(not self.right_known)


@dataclass(frozen=True)
class RoamyEntry:
    idx: int
    mode: str
    location: str
    tokens: Tuple[str, ...]
    root: str
    status: str


@dataclass(frozen=True)
class NonBoatLine:
    line: int
    mode: str
    selected_phrase: str
    tokens: Tuple[str, ...]
    icon_group: int
    icon_pos: int


@dataclass(frozen=True)
class MappingRecord:
    entry_idx: int
    mode: str
    location: str
    stage2_status: str
    matched_line: int
    line_phrase: str
    match_score: int
    icon_group: int
    icon_pos: int
    extracted_letter: str


@dataclass(frozen=True)
class PipelineResult:
    pipeline_id: str
    pair_model: str
    placement: str
    roamy_transform: str
    pair_count: int
    roamy_total: int
    roamy_used: int
    inserted_nonempty: int
    unknown_sides: int
    roamy_coverage: float
    nonempty_coverage: float
    vowel_ratio: float
    anchor_hits: int
    score: int
    insertion_stream: str
    assembled_preview: str


def norm_ascii(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = text.upper()
    text = NON_ALNUM_RE.sub(" ", text)
    text = WS_RE.sub(" ", text).strip()
    return text


def compact(text: str) -> str:
    return norm_ascii(text).replace(" ", "")


def load_pairs() -> List[PairRow]:
    out: List[PairRow] = []
    with INPUT_PAIRS.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            pair_status = (row.get("pair_status") or "").strip().lower()
            right_index_raw = (row.get("right_index") or "").strip()
            # M1 file does not use `pair_kind`; skip the final tail row explicitly.
            if pair_status == "tail" or not right_index_raw:
                continue
            pair_id = int(row["pair_id"])
            left_index = row.get("left_index", "").strip() or "X"
            right_index = row.get("right_index", "").strip() or "Y"

            left_known = row.get("left_known", "").strip() == "1"
            right_known = row.get("right_known", "").strip() == "1"

            left = compact(row.get("left_location_norm", ""))
            right = compact(row.get("right_location_norm", ""))
            if not left:
                left = f"UNK{left_index}"
            if not right:
                right = f"UNK{right_index}"

            out.append(
                PairRow(
                    pair_id=pair_id,
                    left=left,
                    right=right,
                    left_known=left_known,
                    right_known=right_known,
                )
            )
    return out


def load_roamy_nonboat() -> List[RoamyEntry]:
    out: List[RoamyEntry] = []
    with INPUT_ROAMY.open("r", encoding="utf-8", errors="ignore", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        idx = 0
        for row in reader:
            mode = row.get("mode", "").strip().lower()
            if mode not in {"car", "horse", "plane"}:
                continue
            idx += 1
            loc = norm_ascii(row.get("location_strong", ""))
            tokens = tuple(loc.split()) if loc else tuple()
            root = tokens[0] if tokens else ""
            out.append(
                RoamyEntry(
                    idx=idx,
                    mode=mode,
                    location=loc,
                    tokens=tokens,
                    root=root,
                    status=row.get("status", "").strip() or "Unknown",
                )
            )
    return out


def load_nonboat_lines() -> List[NonBoatLine]:
    out: List[NonBoatLine] = []
    with INPUT_ROWS.open("r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        for row in reader:
            mode = row.get("mode", "").strip().lower()
            if mode not in {"car", "horse", "plane"}:
                continue
            try:
                icon_group = int(row.get("icon_group", "0"))
                icon_pos = int(row.get("icon_pos_in_group", "0"))
            except ValueError:
                continue
            if icon_group <= 0 or icon_pos <= 0:
                continue
            selected = norm_ascii(row.get("selected_phrase", ""))
            out.append(
                NonBoatLine(
                    line=int(row["line"]),
                    mode=mode,
                    selected_phrase=selected,
                    tokens=tuple(selected.split()),
                    icon_group=icon_group,
                    icon_pos=icon_pos,
                )
            )
    out.sort(key=lambda r: r.line)
    return out


def overlap_score(a: Sequence[str], b: Sequence[str]) -> int:
    if not a or not b:
        return 0
    sa = set(a)
    sb = set(b)
    common = len(sa & sb)
    score = common * 100
    if a[0] == b[0]:
        score += 40
    score -= abs(len(a) - len(b)) * 5
    return score


def extract_by_group_pos(tokens: Sequence[str], icon_group: int, icon_pos: int) -> str:
    if icon_group <= len(tokens):
        token = tokens[icon_group - 1]
        if len(token) >= icon_pos:
            return token[icon_pos - 1]
    if icon_group == 1:
        joined = "".join(tokens)
        if len(joined) >= icon_pos:
            return joined[icon_pos - 1]
    return ""


def build_index_mapping(
    roamy_entries: List[RoamyEntry], nonboat_lines: List[NonBoatLine]
) -> Dict[int, MappingRecord]:
    by_mode: Dict[str, List[NonBoatLine]] = {"car": [], "horse": [], "plane": []}
    for line in nonboat_lines:
        by_mode[line.mode].append(line)

    candidate_edges: List[Tuple[int, int, int]] = []
    for e in roamy_entries:
        for line in by_mode[e.mode]:
            if not line.tokens:
                continue
            score = overlap_score(e.tokens, line.tokens)
            if score >= 120:
                candidate_edges.append((score, e.idx, line.line))
    candidate_edges.sort(reverse=True)

    line_by_id = {line.line: line for line in nonboat_lines}
    entry_by_id = {e.idx: e for e in roamy_entries}
    used_entries = set()
    used_lines = set()
    mapping: Dict[int, MappingRecord] = {}

    for score, entry_idx, line_id in candidate_edges:
        if entry_idx in used_entries or line_id in used_lines:
            continue
        entry = entry_by_id[entry_idx]
        line = line_by_id[line_id]
        letter = extract_by_group_pos(entry.tokens, line.icon_group, line.icon_pos)
        mapping[entry_idx] = MappingRecord(
            entry_idx=entry.idx,
            mode=entry.mode,
            location=entry.location,
            stage2_status=entry.status,
            matched_line=line.line,
            line_phrase=line.selected_phrase,
            match_score=score,
            icon_group=line.icon_group,
            icon_pos=line.icon_pos,
            extracted_letter=letter,
        )
        used_entries.add(entry_idx)
        used_lines.add(line_id)

    return mapping


def build_mode_order_mapping(
    roamy_entries: List[RoamyEntry], nonboat_lines: List[NonBoatLine]
) -> Dict[int, MappingRecord]:
    by_mode_lines: Dict[str, List[NonBoatLine]] = {"car": [], "horse": [], "plane": []}
    by_mode_entries: Dict[str, List[RoamyEntry]] = {"car": [], "horse": [], "plane": []}

    for line in nonboat_lines:
        by_mode_lines[line.mode].append(line)
    for entry in roamy_entries:
        by_mode_entries[entry.mode].append(entry)

    mapping: Dict[int, MappingRecord] = {}
    for mode in ("car", "horse", "plane"):
        lines = sorted(by_mode_lines[mode], key=lambda x: x.line)
        entries = by_mode_entries[mode]
        for entry, line in zip(entries, lines):
            letter = extract_by_group_pos(entry.tokens, line.icon_group, line.icon_pos)
            mapping[entry.idx] = MappingRecord(
                entry_idx=entry.idx,
                mode=entry.mode,
                location=entry.location,
                stage2_status=entry.status,
                matched_line=line.line,
                line_phrase=line.selected_phrase,
                match_score=0,
                icon_group=line.icon_group,
                icon_pos=line.icon_pos,
                extracted_letter=letter,
            )
    return mapping


def roamy_unit(
    entry: RoamyEntry,
    transform: str,
    idx_map: Dict[int, MappingRecord],
    idx_map_mode_order: Dict[int, MappingRecord],
) -> str:
    if transform == "location_compact":
        return "".join(entry.tokens)
    if transform == "root_token":
        return entry.root
    if transform == "root_first":
        return entry.root[:1]
    if transform == "root_last":
        return entry.root[-1:] if entry.root else ""
    if transform == "icon_index":
        rec = idx_map.get(entry.idx)
        return rec.extracted_letter if rec else ""
    if transform == "icon_index_mode_order":
        rec = idx_map_mode_order.get(entry.idx)
        return rec.extracted_letter if rec else ""
    raise ValueError(f"unknown transform: {transform}")


def count_anchor_hits(text: str) -> int:
    return sum(1 for a in ANCHORS if a in text)


def vowel_ratio(text: str) -> float:
    letters = re.sub(r"[^A-Z]", "", text)
    if not letters:
        return 0.0
    vowels = sum(1 for c in letters if c in "AEIOU")
    return vowels / len(letters)


def score_pipeline(
    anchor_hits: int,
    inserted_nonempty: int,
    roamy_used: int,
    roamy_total: int,
    unknown_sides: int,
    pair_count: int,
    v_ratio: float,
    pair_model: str,
    placement: str,
) -> int:
    nonempty_cov = inserted_nonempty / roamy_used if roamy_used else 0.0
    roamy_cov = roamy_used / roamy_total if roamy_total else 0.0

    score = 0
    score += anchor_hits * 40
    score += round(20 * nonempty_cov)
    score += round(15 * roamy_cov)
    score += round(15 * (1 - (unknown_sides / max(1, 2 * pair_count))))
    score += round(10 * (1 - min(1.0, abs(v_ratio - 0.38) / 0.38)))
    if pair_model == "m1_all_full":
        score += 4
    if placement == "between_answers":
        score += 3
    return score


def build_pipeline(
    pair_model: str,
    pairs: List[PairRow],
    placement: str,
    transform: str,
    roamy_entries: List[RoamyEntry],
    idx_map: Dict[int, MappingRecord],
    idx_map_mode_order: Dict[int, MappingRecord],
) -> PipelineResult:
    pair_count = len(pairs)
    roamy_total = len(roamy_entries)

    inserts: List[str] = [
        roamy_unit(e, transform, idx_map, idx_map_mode_order) for e in roamy_entries
    ]
    if placement == "between_answers":
        roamy_used = min(pair_count, roamy_total)
        rendered_segments: List[str] = []
        for i, pair in enumerate(pairs):
            if i < roamy_used:
                ins = inserts[i]
                seg = f"{pair.left} {ins} {pair.right}".strip()
            else:
                seg = f"{pair.left} {pair.right}".strip()
            rendered_segments.append(WS_RE.sub(" ", seg))
        assembled = " | ".join(rendered_segments)
        inserted_values = inserts[:roamy_used]
    elif placement == "between_pair_chunks":
        roamy_used = min(max(pair_count - 1, 0), roamy_total)
        rendered_segments = []
        inserted_values = []
        for i, pair in enumerate(pairs):
            rendered_segments.append(f"{pair.left}-{pair.right}")
            if i < roamy_used:
                rendered_segments.append(inserts[i])
                inserted_values.append(inserts[i])
        assembled = " | ".join(rendered_segments)
    else:
        raise ValueError(f"unknown placement: {placement}")

    inserted_nonempty = sum(1 for v in inserted_values if v)
    unknown_sides = sum(p.unknown_sides for p in pairs)
    insertion_stream = "".join(v for v in inserted_values if v)
    anchors = count_anchor_hits(insertion_stream)
    v_ratio = vowel_ratio(insertion_stream)
    score = score_pipeline(
        anchor_hits=anchors,
        inserted_nonempty=inserted_nonempty,
        roamy_used=roamy_used,
        roamy_total=roamy_total,
        unknown_sides=unknown_sides,
        pair_count=pair_count,
        v_ratio=v_ratio,
        pair_model=pair_model,
        placement=placement,
    )
    preview = assembled[:220] + ("..." if len(assembled) > 220 else "")
    return PipelineResult(
        pipeline_id=f"{pair_model}__{placement}__{transform}",
        pair_model=pair_model,
        placement=placement,
        roamy_transform=transform,
        pair_count=pair_count,
        roamy_total=roamy_total,
        roamy_used=roamy_used,
        inserted_nonempty=inserted_nonempty,
        unknown_sides=unknown_sides,
        roamy_coverage=(roamy_used / roamy_total) if roamy_total else 0.0,
        nonempty_coverage=(inserted_nonempty / roamy_used) if roamy_used else 0.0,
        vowel_ratio=v_ratio,
        anchor_hits=anchors,
        score=score,
        insertion_stream=insertion_stream,
        assembled_preview=preview,
    )


def write_index_map(
    roamy_entries: List[RoamyEntry],
    idx_map: Dict[int, MappingRecord],
    out_path: Path,
) -> None:
    with out_path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerow(
            [
                "entry_idx",
                "mode",
                "location",
                "stage2_status",
                "matched_line",
                "line_phrase",
                "match_score",
                "icon_group",
                "icon_pos",
                "extracted_letter",
            ]
        )
        for entry in roamy_entries:
            rec = idx_map.get(entry.idx)
            if rec:
                writer.writerow(
                    [
                        rec.entry_idx,
                        rec.mode,
                        rec.location,
                        rec.stage2_status,
                        rec.matched_line,
                        rec.line_phrase,
                        rec.match_score,
                        rec.icon_group,
                        rec.icon_pos,
                        rec.extracted_letter,
                    ]
                )
            else:
                writer.writerow(
                    [
                        entry.idx,
                        entry.mode,
                        entry.location,
                        entry.status,
                        "",
                        "",
                        "",
                        "",
                        "",
                        "",
                    ]
                )


def write_outputs(
    pipelines: List[PipelineResult],
    roamy_entries: List[RoamyEntry],
    idx_map: Dict[int, MappingRecord],
    idx_map_mode_order: Dict[int, MappingRecord],
) -> None:
    with OUTPUT_SWEEP_TSV.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerow(
            [
                "rank",
                "pipeline_id",
                "pair_model",
                "placement",
                "roamy_transform",
                "score",
                "pair_count",
                "roamy_total",
                "roamy_used",
                "inserted_nonempty",
                "unknown_sides",
                "roamy_coverage",
                "nonempty_coverage",
                "vowel_ratio",
                "anchor_hits",
                "insertion_stream_preview",
                "assembled_preview",
            ]
        )
        for rank, p in enumerate(pipelines, start=1):
            writer.writerow(
                [
                    rank,
                    p.pipeline_id,
                    p.pair_model,
                    p.placement,
                    p.roamy_transform,
                    p.score,
                    p.pair_count,
                    p.roamy_total,
                    p.roamy_used,
                    p.inserted_nonempty,
                    p.unknown_sides,
                    f"{p.roamy_coverage:.4f}",
                    f"{p.nonempty_coverage:.4f}",
                    f"{p.vowel_ratio:.4f}",
                    p.anchor_hits,
                    p.insertion_stream[:160],
                    p.assembled_preview,
                ]
            )

    matched = len(idx_map)
    extracted = sum(1 for rec in idx_map.values() if rec.extracted_letter)
    unresolved = len(roamy_entries) - matched
    mode_order_matched = len(idx_map_mode_order)
    mode_order_extracted = sum(1 for rec in idx_map_mode_order.values() if rec.extracted_letter)
    mode_order_unresolved = len(roamy_entries) - mode_order_matched

    md_lines: List[str] = []
    md_lines.append("# Frontier M1 + Roamy Operator Sweep")
    md_lines.append("")
    md_lines.append("Generated by `run_frontier_m1_roamy_sweep.py`.")
    md_lines.append("")
    md_lines.append("## Inputs")
    md_lines.append("")
    md_lines.append(f"- Stage 1 pair model input: `{INPUT_PAIRS.as_posix()}`")
    md_lines.append(f"- Roamy non-boat set input: `{INPUT_ROAMY.as_posix()}`")
    md_lines.append(f"- Non-boat icon geometry input: `{INPUT_ROWS.as_posix()}`")
    md_lines.append("")
    md_lines.append("## Mapping Coverage")
    md_lines.append("")
    md_lines.append(f"- Roamy entries (non-boat): `{len(roamy_entries)}`")
    md_lines.append(f"- Matched to non-boat lines: `{matched}`")
    md_lines.append(f"- Extracted icon-index letters available: `{extracted}`")
    md_lines.append(f"- Unmatched (no icon-index letter): `{unresolved}`")
    md_lines.append(f"- Mapping TSV: `{OUTPUT_INDEX_MAP_TSV.as_posix()}`")
    md_lines.append("")
    md_lines.append("- Mode-order mapping (deterministic fallback):")
    md_lines.append(f"  - Matched: `{mode_order_matched}`")
    md_lines.append(f"  - Extracted letters: `{mode_order_extracted}`")
    md_lines.append(f"  - Unmatched: `{mode_order_unresolved}`")
    md_lines.append(f"  - Mapping TSV: `{OUTPUT_INDEX_MAP_MODE_ORDER_TSV.as_posix()}`")
    md_lines.append("")
    md_lines.append("## Pipeline Grid")
    md_lines.append("")
    md_lines.append("- Pair models: `m1_all_full`, `m1_both_known`")
    md_lines.append("- Placements: `between_answers`, `between_pair_chunks`")
    md_lines.append(
        "- Roamy transforms: `location_compact`, `root_token`, `root_first`, `root_last`, `icon_index`, `icon_index_mode_order`"
    )
    md_lines.append(f"- Total pipelines tested: `{len(pipelines)}`")
    md_lines.append("")
    md_lines.append("## Top Pipelines")
    md_lines.append("")
    for i, p in enumerate(pipelines[:8], start=1):
        md_lines.append(f"### {i}. `{p.pipeline_id}`")
        md_lines.append("")
        md_lines.append(
            f"- score={p.score}, pair_count={p.pair_count}, roamy_used={p.roamy_used}, nonempty={p.inserted_nonempty}, unknown_sides={p.unknown_sides}, anchors={p.anchor_hits}"
        )
        md_lines.append(
            f"- coverage: roamy={p.roamy_coverage:.2%}, inserted_nonempty={p.nonempty_coverage:.2%}, vowel_ratio={p.vowel_ratio:.2f}"
        )
        md_lines.append(f"- insertion stream preview: `{p.insertion_stream[:140]}`")
        md_lines.append("")

    md_lines.append("## Notes")
    md_lines.append("")
    md_lines.append(
        "- This is a constrained operator sweep only; it does not claim final decode correctness."
    )
    md_lines.append(
        "- Pipelines with low `inserted_nonempty` on `icon_index` indicate missing/ambiguous location-to-line mappings."
    )
    md_lines.append(
        "- Use this ranking to pick one or two deterministic assembly recipes for deeper manual checks."
    )
    md_lines.append("")
    md_lines.append(f"Full TSV: `{OUTPUT_SWEEP_TSV.as_posix()}`")
    md_lines.append("")

    OUTPUT_SWEEP_MD.write_text("\n".join(md_lines).rstrip() + "\n", encoding="utf-8")


def main() -> None:
    all_pairs = load_pairs()
    roamy_entries = load_roamy_nonboat()
    nonboat_lines = load_nonboat_lines()
    idx_map = build_index_mapping(roamy_entries, nonboat_lines)
    idx_map_mode_order = build_mode_order_mapping(roamy_entries, nonboat_lines)

    pair_models: Dict[str, List[PairRow]] = {
        "m1_all_full": all_pairs,
        "m1_both_known": [p for p in all_pairs if p.left_known and p.right_known],
    }
    placements = ["between_answers", "between_pair_chunks"]
    transforms = [
        "location_compact",
        "root_token",
        "root_first",
        "root_last",
        "icon_index",
        "icon_index_mode_order",
    ]

    results: List[PipelineResult] = []
    for pair_model, pairs in pair_models.items():
        for placement in placements:
            for transform in transforms:
                results.append(
                    build_pipeline(
                        pair_model=pair_model,
                        pairs=pairs,
                        placement=placement,
                        transform=transform,
                        roamy_entries=roamy_entries,
                        idx_map=idx_map,
                        idx_map_mode_order=idx_map_mode_order,
                    )
                )
    results.sort(
        key=lambda p: (
            -p.score,
            -p.anchor_hits,
            -p.nonempty_coverage,
            -p.roamy_coverage,
            p.pipeline_id,
        )
    )

    write_index_map(roamy_entries, idx_map, OUTPUT_INDEX_MAP_TSV)
    write_index_map(roamy_entries, idx_map_mode_order, OUTPUT_INDEX_MAP_MODE_ORDER_TSV)
    write_outputs(results, roamy_entries, idx_map, idx_map_mode_order)

    print(f"pipelines={len(results)}")
    print(f"pair_models={len(pair_models)}")
    print(f"roamy_entries={len(roamy_entries)}")
    print(f"matched_index_rows={len(idx_map)}")
    print(f"matched_mode_order_rows={len(idx_map_mode_order)}")
    print(f"output_tsv={OUTPUT_SWEEP_TSV.as_posix()}")
    print(f"output_md={OUTPUT_SWEEP_MD.as_posix()}")


if __name__ == "__main__":
    main()
