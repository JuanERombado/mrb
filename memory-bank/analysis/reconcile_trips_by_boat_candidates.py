#!/usr/bin/env python3
from __future__ import annotations

import csv
import json
import re
import unicodedata
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List


PROJECT_ROOT = Path(__file__).resolve().parents[2]
ANALYSIS_DIR = PROJECT_ROOT / "memory-bank" / "analysis"

INPUT_JSON = ANALYSIS_DIR / "trips-by-boat-row-candidates.json"
OUTPUT_JSON = ANALYSIS_DIR / "trips-by-boat-row-candidates-reconciled.json"
OUTPUT_TSV = ANALYSIS_DIR / "trips-by-boat-row-candidates-reconciled.tsv"
OUTPUT_MATRIX_TSV = ANALYSIS_DIR / "trips-by-boat-row-candidate-matrix.tsv"
OUTPUT_SUMMARY_MD = ANALYSIS_DIR / "trips-by-boat-row-candidates-summary.md"
DASHBOARD_HTML = ANALYSIS_DIR / "trips-by-boat-final-solve.html"


LETTER_RE = re.compile(r"[A-Z]")
WS_RE = re.compile(r"\s+")
NON_WORD_RE = re.compile(r"[^A-Z0-9 ]+")

CONFIDENCE_RANK = {
    "Confirmed": 4,
    "Probable": 3,
    "Candidate": 2,
    "Unconfirmed": 1,
    "Unknown": 0,
}


ICON_REQUIRED_LETTER = {
    "BROWN_BOAT": "A",
    "SILVER_BOAT": "R",
    "PURPLE_BOAT": "T",
    "GREEN_BOAT": "S",
    "GOLD_BOAT": "E",
    "RED_CAR": "I",
    "PURPLE_CAR": "M",
    "BLUE_CAR": "C",
    "BLACK_CAR": "Y",
    "YELLOW_CAR": "U",
    "GREEN_CAR": "B",
    "YELLOW_HORSE": "W",
    "RED_HORSE": "H",
    "GREEN_HORSE": "V",
    "PURPLE_HORSE": "G",
    "BLUE_HORSE": "D",
    "BLACK_HORSE": "K",
    "GREEN_PLANE": "N",
    "RED_PLANE": "O",
    "BLUE_PLANE": "J",
    "YELLOW_PLANE": "P",
    "PURPLE_PLANE": "L",
    "BLACK_PLANE": "F",
}


MANUAL_ADDITIONS = {
    # Open-boat atlas pools (kept as multi-candidate for review, not promoted).
    # These satisfy row geometry + icon-letter constraints but need puzzle-source
    # corroboration before any single-candidate promotion.
    8: [
        {
            "phrase": "GABORONE BOTSWANA",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "COLUMBIA MISSOURI",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "TLOKWENG BOTSWANA",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "RAMOTSWA BOTSWANA",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "BOBONONG BOTSWANA",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
    ],
    16: [
        {
            "phrase": "TANGIER MOROCCO",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "CALABAR NIGERIA",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "WINDSOR ONTARIO",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "SHKODER ALBANIA",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "WETZLAR GERMANY",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "JUPITER FLORIDA",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
    ],
    28: [
        {
            "phrase": "KATSUSHIKA JAPAN",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "CHALISGAON INDIA",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "ANKLESHWAR INDIA",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "FORBESGANJ INDIA",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "NAWANSHAHR INDIA",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "SANKESHWAR INDIA",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
    ],
    57: [
        {
            "phrase": "SEOUL SEOUL",
            "source": "atlas.pool",
            "confidence": "Probable",
        },
        {
            "phrase": "DELHI DELHI",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "SANAA YEMEN",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "RUIRU KENYA",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "PATAN NEPAL",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "PLANO TEXAS",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "THIKA KENYA",
            "source": "atlas.pool",
            "confidence": "Unconfirmed",
        },
    ],
    # Known Stage 1 location that cleanly fits row geometry but was missing
    # from the initial expansion pass.
    13: [
        {
            "phrase": "UPPER HUTT NEW ZEALAND",
            "source": "manual.addition",
            "confidence": "Probable",
        },
        {
            "phrase": "LOWER HUTT NEW ZEALAND",
            "source": "clue-board.screenshot",
            "confidence": "Probable",
        }
    ],
    # "TOAD SUCK, AR" can appear as concatenated city token.
    71: [
        {
            "phrase": "TOADSUCK ARKANSAS",
            "source": "manual.addition",
            "confidence": "Probable",
        }
    ],
    # Focused attack candidates from geometry + clue corpus cross-checks.
    17: [
        {
            "phrase": "SUCRE BOLIVIA",
            "source": "focused.attack",
            "confidence": "Probable",
        }
    ],
    50: [
        {
            "phrase": "CASABLANCA MOROCCO",
            "source": "focused.attack",
            "confidence": "Probable",
        }
    ],
    74: [
        {
            "phrase": "QUEENSLAND AUSTRALIA",
            "source": "focused.attack",
            "confidence": "Probable",
        }
    ],
    76: [
        {
            "phrase": "DOHA QATAR",
            "source": "focused.attack",
            "confidence": "Probable",
        }
    ],
    # Atlas-elimination hypotheses (geometry + icon-letter constraints only).
    # Keep confidence low until corroborated by clue provenance/community solve notes.
    22: [
        {
            "phrase": "CHAI NAT THAILAND",
            "source": "atlas.hypothesis",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "HUAI YOT THAILAND",
            "source": "atlas.hypothesis",
            "confidence": "Unconfirmed",
        },
        {
            "phrase": "DIVO COT EDIVOIRE",
            "source": "clue-board.screenshot",
            "confidence": "Probable",
        },
    ],
    54: [
        {
            "phrase": "ALOFI NIUE",
            "source": "atlas.hypothesis",
            "confidence": "Unconfirmed",
        }
    ],
    67: [
        {
            "phrase": "MARINA GORKA BELARUS",
            "source": "atlas.hypothesis",
            "confidence": "Unconfirmed",
        }
    ],
    72: [
        {
            "phrase": "SUNGAI SIPUT MALAYSIA",
            "source": "atlas.hypothesis",
            "confidence": "Unconfirmed",
        }
    ],
    75: [
        {
            "phrase": "KUTNA HORA CZECHIA",
            "source": "atlas.hypothesis",
            "confidence": "Unconfirmed",
        }
    ],
    86: [
        {
            "phrase": "ANTANANARIVO MADAGASCAR",
            "source": "atlas.hypothesis",
            "confidence": "Unconfirmed",
        }
    ],
}


SCREENSHOT_PREFERENCES = {
    13: {
        "phrase": "LOWER HUTT NEW ZEALAND",
        "reason": "clue-board screenshot shows LOWER HU[icon]T NEW ZEALAND pattern",
        "source": "clue-board.screenshot",
        "confidence": "Probable",
    },
    70: {
        "phrase": "DEKALB ILLINOIS",
        "reason": "clue-board screenshot shows DEK[icon]AB ILLINOIS pattern",
        "source": "clue-board.screenshot",
        "confidence": "Probable",
    },
    22: {
        "phrase": "DIVO COT EDIVOIRE",
        "reason": "latest clue-board crop shows DIVO CO[icon] EDIVOIRE with line 22 geometry",
        "source": "clue-board.screenshot",
        "confidence": "Probable",
    },
}


@dataclass
class Candidate:
    phrase: str
    source: str
    confidence: str
    phrase_norm: str
    root_key: str
    sig_key: str
    score: int


def norm_ascii(text: str) -> str:
    text = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode("ascii")
    text = text.upper().strip()
    text = WS_RE.sub(" ", text)
    return text


def phrase_norm_for_compare(text: str) -> str:
    text = norm_ascii(text)
    text = NON_WORD_RE.sub(" ", text)
    text = WS_RE.sub(" ", text).strip()
    return text


def phrase_sig(text: str) -> str:
    return "".join(LETTER_RE.findall(norm_ascii(text)))


def root_key(text: str) -> str:
    cleaned = phrase_norm_for_compare(text)
    if not cleaned:
        return ""
    return cleaned.split(" ")[0]


def phrase_letter_groups(text: str) -> List[str]:
    words = norm_ascii(text).split(" ")
    out = []
    for word in words:
        letters = "".join(LETTER_RE.findall(word))
        out.append(letters)
    return out


def geometry_match(row: dict, phrase: str) -> bool:
    groups = phrase_letter_groups(phrase)
    target_lens = [int(x) for x in str(row["group_lengths"]).split("-")]
    if len(groups) != len(target_lens):
        return False
    lens = [len(g) for g in groups]
    if lens != target_lens:
        return False

    group_idx = int(row["icon_group"]) - 1
    pos_idx = int(row["icon_pos_in_group"]) - 1
    if not (0 <= group_idx < len(groups)):
        return False
    group = groups[group_idx]
    if not (0 <= pos_idx < len(group)):
        return False

    required = str(row.get("required_letter") or "").upper()
    if not required:
        required = ICON_REQUIRED_LETTER.get(str(row.get("icon", "")), "")
    if not required:
        return False
    return group[pos_idx] == required


def candidate_from_raw(entry: dict) -> Candidate:
    conf = entry.get("confidence") or "Unknown"
    phrase = norm_ascii(entry.get("phrase", ""))
    return Candidate(
        phrase=phrase,
        source=entry.get("source", ""),
        confidence=conf,
        phrase_norm=phrase_norm_for_compare(phrase),
        root_key=root_key(phrase),
        sig_key=phrase_sig(phrase),
        score=CONFIDENCE_RANK.get(conf, 0),
    )


def dedupe_candidates(candidates: List[Candidate]) -> List[Candidate]:
    by_sig: Dict[str, Candidate] = {}
    for candidate in candidates:
        if not candidate.phrase:
            continue
        prev = by_sig.get(candidate.sig_key)
        if prev is None:
            by_sig[candidate.sig_key] = candidate
            continue
        if candidate.score > prev.score:
            by_sig[candidate.sig_key] = candidate
            continue
        if candidate.score == prev.score and len(candidate.phrase) > len(prev.phrase):
            by_sig[candidate.sig_key] = candidate
    return sorted(by_sig.values(), key=lambda c: (-c.score, c.phrase))


def apply_manual_additions(rows: List[dict]) -> None:
    by_line = {int(r["line"]): r for r in rows}
    for line, additions in MANUAL_ADDITIONS.items():
        row = by_line.get(line)
        if row is None:
            continue
        existing = row.get("candidates", [])
        for addition in additions:
            phrase = addition["phrase"]
            if not geometry_match(row, phrase):
                continue
            sig = phrase_sig(phrase)
            if any(phrase_sig(c.get("phrase", "")) == sig for c in existing):
                continue
            existing.append(addition)
        row["candidates"] = existing


def reconcile_rows(rows: List[dict]) -> List[dict]:
    apply_manual_additions(rows)

    # Step 1: candidate dedupe within each row.
    prepared = []
    for row in rows:
        candidates_raw = [candidate_from_raw(c) for c in row.get("candidates", [])]
        candidates_clean = [c for c in candidates_raw if geometry_match(row, c.phrase)]
        candidates = dedupe_candidates(candidates_clean)
        prepared.append((row, candidates))

    # Step 2: build roots already uniquely occupied in each mode.
    unique_roots_by_mode: Dict[str, set] = defaultdict(set)
    for row, candidates in prepared:
        if len(candidates) != 1:
            continue
        mode = str(row.get("mode", ""))
        unique_roots_by_mode[mode].add(candidates[0].root_key)

    # Step 3: filter multi-candidate rows by occupied roots.
    reconciled = []
    for row, candidates in prepared:
        mode = str(row.get("mode", ""))
        line_num = int(row["line"])
        raw_count = len(candidates)
        filtered = candidates
        reason = ""
        status = "open"

        if raw_count > 1:
            occupied = unique_roots_by_mode.get(mode, set())
            pruned = [c for c in candidates if c.root_key not in occupied]
            if len(pruned) == 1:
                filtered = pruned
                reason = "uniqueness pass removed roots already used by single-candidate lines"
                status = "deduced"
            elif len(pruned) >= 2:
                filtered = pruned
                reason = "multiple candidates remain after uniqueness pass"
                status = "multi"
            else:
                reason = "all options collided with occupied roots; left unpruned"
                status = "multi"
        elif raw_count == 1:
            status = "confirmed" if str(row.get("line_status", "")) == "locked" else "candidate"
            reason = "single candidate"
        else:
            status = "open"
            reason = "no candidate currently fits constraints"

        preference = SCREENSHOT_PREFERENCES.get(line_num)
        if preference and filtered:
            pref_sig = phrase_sig(preference["phrase"])
            pref_candidate = next((c for c in filtered if c.sig_key == pref_sig), None)
            if pref_candidate is not None:
                pref_source = preference.get("source")
                pref_conf = preference.get("confidence")
                if pref_source:
                    pref_candidate.source = pref_source
                if pref_conf:
                    pref_candidate.confidence = pref_conf
                    pref_candidate.score = CONFIDENCE_RANK.get(pref_conf, pref_candidate.score)
                filtered = [pref_candidate]
                status = "deduced"
                reason = preference.get("reason") or "line selected from screenshot evidence"

        selected = filtered[0].phrase if len(filtered) == 1 else ""

        reconciled_row = {
            "line": line_num,
            "mode": row.get("mode", ""),
            "icon": row.get("icon", ""),
            "group_lengths": row.get("group_lengths", ""),
            "required_letter": row.get("required_letter", ""),
            "icon_group": int(row.get("icon_group", 0)),
            "icon_pos_in_group": int(row.get("icon_pos_in_group", 0)),
            "line_status_raw": row.get("line_status", ""),
            "locked_or_selected_phrase_raw": row.get("locked_or_selected_phrase", ""),
            "candidate_count_raw": raw_count,
            "candidate_count": len(filtered),
            "selected_phrase": selected,
            "selection_status": status,
            "selection_reason": reason,
            "candidates": [
                {
                    "phrase": c.phrase,
                    "source": c.source,
                    "confidence": c.confidence,
                    "root_key": c.root_key,
                    "sig_key": c.sig_key,
                }
                for c in filtered
            ],
        }
        reconciled.append(reconciled_row)

    reconciled.sort(key=lambda r: int(r["line"]))
    return reconciled


def write_outputs(rows: List[dict]) -> None:
    OUTPUT_JSON.write_text(json.dumps(rows, indent=2), encoding="utf-8")

    with OUTPUT_TSV.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerow(
            [
                "line",
                "mode",
                "icon",
                "group_lengths",
                "required_letter",
                "icon_group",
                "icon_pos_in_group",
                "selection_status",
                "selected_phrase",
                "candidate_count",
                "candidate_rank",
                "candidate_phrase",
                "candidate_source",
                "candidate_confidence",
                "selection_reason",
            ]
        )
        for row in rows:
            candidates = row["candidates"] or []
            if not candidates:
                writer.writerow(
                    [
                        row["line"],
                        row["mode"],
                        row["icon"],
                        row["group_lengths"],
                        row["required_letter"],
                        row["icon_group"],
                        row["icon_pos_in_group"],
                        row["selection_status"],
                        row["selected_phrase"],
                        row["candidate_count"],
                        "",
                        "",
                        "",
                        "",
                        row["selection_reason"],
                    ]
                )
                continue
            for idx, candidate in enumerate(candidates, start=1):
                writer.writerow(
                    [
                        row["line"],
                        row["mode"],
                        row["icon"],
                        row["group_lengths"],
                        row["required_letter"],
                        row["icon_group"],
                        row["icon_pos_in_group"],
                        row["selection_status"],
                        row["selected_phrase"],
                        row["candidate_count"],
                        idx,
                        candidate["phrase"],
                        candidate["source"],
                        candidate["confidence"],
                        row["selection_reason"],
                    ]
                )

    with OUTPUT_MATRIX_TSV.open("w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, delimiter="\t")
        writer.writerow(
            [
                "line",
                "mode",
                "icon",
                "group_lengths",
                "required_letter",
                "selection_status",
                "selected_phrase",
                "candidate_count",
                "all_candidates",
                "selection_reason",
            ]
        )
        for row in rows:
            all_candidates = " | ".join(c["phrase"] for c in row["candidates"])
            writer.writerow(
                [
                    row["line"],
                    row["mode"],
                    row["icon"],
                    row["group_lengths"],
                    row["required_letter"],
                    row["selection_status"],
                    row["selected_phrase"],
                    row["candidate_count"],
                    all_candidates,
                    row["selection_reason"],
                ]
            )

    total = len(rows)
    status_counts: Dict[str, int] = defaultdict(int)
    boat_open = []
    boat_multi = []
    for row in rows:
        status_counts[row["selection_status"]] += 1
        if row["mode"] == "boat" and row["selection_status"] == "open":
            boat_open.append(row["line"])
        if row["mode"] == "boat" and row["selection_status"] == "multi":
            boat_multi.append(row["line"])

    summary_lines = [
        "# Trips-by-Boat Candidate Reconciliation Summary",
        "",
        f"Generated from: `{INPUT_JSON.as_posix()}`",
        f"Rows: `{total}`",
        "",
        "## Selection Status Counts",
        "",
    ]
    for key in sorted(status_counts.keys()):
        summary_lines.append(f"- `{key}`: {status_counts[key]}")
    summary_lines.extend(
        [
            "",
            "## Boat Rows Still Open",
            "",
            "- " + (", ".join(str(x) for x in boat_open) if boat_open else "(none)"),
            "",
            "## Boat Rows Still Multi-Candidate",
            "",
            "- " + (", ".join(str(x) for x in boat_multi) if boat_multi else "(none)"),
            "",
            "## Files",
            "",
            f"- `{OUTPUT_JSON.as_posix()}`",
            f"- `{OUTPUT_TSV.as_posix()}`",
            f"- `{OUTPUT_MATRIX_TSV.as_posix()}`",
        ]
    )
    OUTPUT_SUMMARY_MD.write_text("\n".join(summary_lines) + "\n", encoding="utf-8")


def sync_dashboard_embed(rows: List[dict]) -> bool:
    if not DASHBOARD_HTML.exists():
        return False
    html = DASHBOARD_HTML.read_text(encoding="utf-8")
    inline = json.dumps(rows, separators=(",", ":"))
    pattern = r'(<script id="mirror-candidates-json" type="application/json">)(.*?)(</script>)'
    new_html, replaced = re.subn(
        pattern,
        lambda m: m.group(1) + inline + m.group(3),
        html,
        flags=re.S,
    )
    if replaced != 1:
        return False
    DASHBOARD_HTML.write_text(new_html, encoding="utf-8")
    return True


def main() -> None:
    rows = json.loads(INPUT_JSON.read_text(encoding="utf-8"))
    reconciled = reconcile_rows(rows)
    write_outputs(reconciled)
    synced = sync_dashboard_embed(reconciled)

    total = len(reconciled)
    singles = sum(1 for r in reconciled if r["candidate_count"] == 1)
    multis = sum(1 for r in reconciled if r["candidate_count"] > 1)
    zeros = sum(1 for r in reconciled if r["candidate_count"] == 0)
    print(f"rows={total} single={singles} multi={multis} zero={zeros}")

    promoted = [r["line"] for r in reconciled if r["selection_status"] == "deduced"]
    if promoted:
        print("deduced_lines=" + ",".join(str(x) for x in promoted))
    print("dashboard_sync=" + ("ok" if synced else "skipped"))


if __name__ == "__main__":
    main()
