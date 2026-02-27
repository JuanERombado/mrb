# Frontier First-Part Systematic Pass

Updated: 2026-02-23
Scope: `ROAMY RESULTS` + `STAGE ONE ANSWER PAIRS` only.

## 1) ROAMY: What is concretely in-scope
- `Roamy says:` CTA appears on all beast.travel pages we captured (`trips-by-car`, `trips-by-horse`, `trips-by-plane`, `trips-by-boat`).
- CTA text is identical: `BOOK YOUR MILLION-DOLLAR JOURNEY TODAY` linking to `https://mrbeast.salesforce.com/`.
- Salesforce hint stream includes: `Any other Roamy you might ever come across` in the distractions list (Hint #10).
- Current `beast.world` capture redirects to a parked domain lander; no puzzle payload there in local evidence.

Operational read: `ROAMY RESULTS` should mean outputs from official Beast Travel puzzle mechanisms, not random external "Roamy" references.

## 2) Candidate data objects for `ROAMY RESULTS`
- Candidate R1: non-boat Beast Travel outputs (`car+horse+plane`) from `stage2-delfinadap-locations.tsv` -> 40 rows total (15 car, 9 horse, 16 plane).
- Status split for R1: Confirmed=28, Probable=8, Unconfirmed=4.
- Candidate R2: 91-letter Trips-by-Boat instruction string itself (already extracted).
- Candidate R3: caption-derived instruction stream from trip picture captions (if independently extracted and validated).

Most defensible current default: **R1**.

## 3) Stage 1 answer-pair models
- Stage 1 list size: 51. Known answers: 43. Unknown: 8 (indices: 10, 11, 12, 24, 25, 36, 38, 46).
- Pair-model matrix file: `memory-bank/analysis/stage1-pair-model-matrix.tsv`
- Canonical M1 pair table: `memory-bank/analysis/stage1-answer-pairs-m1.tsv`
- M1 pair status split: `18 both_known`, `6 one_known`, `1 both_unknown`, `1 tail`.

### Current ranking (for wording "STAGE ONE ANSWER PAIRS")
1. **M1 (best current):** adjacent pairs over canonical Stage 1 order (`1-2`, `3-4`, ...).
   - Pros: direct language fit to "answer pairs" and reproducible from one canonical list.
   - Cons: includes unsolved entries, and count alignment with R1 still unresolved.
2. **M3 (secondary):** screen+bank-only pairs.
   - Pros: strongest explicit pairing language in official hints.
   - Cons: that language refers to puzzle-clue pairing, not a broad Stage 1 answer-pair operation.
3. **M2/M4:** weak backups; mostly methodological conveniences, not clue-backed.

## 3b) Stage 1 items that are explicitly "pair-shaped"
- Screen+Bank cluster (`index 2..13` in `stage1-delfinadap-51.tsv`):
  - Official hints state each screen clue pairs with one bank clue (12 pairings total, one location output each).
  - This is the strongest *explicit* pairing language in Stage 1 sources.
- Gift Unifier (`index 36`):
  - Notes explicitly reference `(x,y)` coordinate pairs in the golden present matrix puzzle.
  - This is a pair structure, but not obviously "answer pairs" language.
- Location formatting itself:
  - Many answers are multi-part locations (city + country/state), but this is answer format, not a declared pairing mechanic.

## 4) Why this is still blocked
- The clue does not define whether to insert Roamy results **between answers in each pair** vs **between pair chunks**.
- It also does not define whether `ROAMY RESULTS` are full strings, initials, indexed letters, or filtered subset.
- Existing counts therefore admit multiple pipelines; we still need one extra operation constraint from hints/community evidence.

## 5) Immediate focused attack (no brute-force explosion)
1. Lock one canonical Stage 1 ordering only (M1) and freeze it.
2. Use R1 only (40 rows) and test small operator family:
   - token-level insert,
   - first-letter/last-letter insert,
   - indexed-letter insert using icon-derived positions where available.
3. Score outputs by: English-likeness, direct tie to `JIMMYS VAULT`, and reproducibility from source files.
4. Promote only pipelines that survive all deterministic checks; park everything else.

## 6) Controlled sweep result (executed)
- Script added: `memory-bank/analysis/run_frontier_m1_roamy_sweep.py`
- Output ranking: `memory-bank/analysis/frontier-m1-roamy-operator-sweep.tsv`
- Output summary: `memory-bank/analysis/frontier-m1-roamy-operator-sweep.md`
- Icon-index map (best-match): `memory-bank/analysis/frontier-roamy-index-map.tsv`
- Icon-index map (mode-order fallback): `memory-bank/analysis/frontier-roamy-index-map-mode-order.tsv`

### Run summary
- Pipelines tested: `24`
  - 2 pair models (`m1_all_full`, `m1_both_known`)
  - 2 placements (`between_answers`, `between_pair_chunks`)
  - 6 transforms (`location_compact`, `root_token`, `root_first`, `root_last`, `icon_index`, `icon_index_mode_order`)
- Best-match icon mapping coverage:
  - Roamy rows: `40`
  - matched rows: `34`
  - extracted letters available: `33`
  - unmatched: `6`
- All top pipelines returned `anchor_hits=0` (no direct `JIMMY/VAULT/START/STAGE` lexical hit in insertion streams).

### Key insertion streams to track
- `m1_all_full__between_answers__root_last`:
  - `RSIUGTEYLYLTANNOAEHOEOYAA`
- `m1_all_full__between_answers__icon_index`:
  - `MIIIIYIBIUCWVHWGDHWKJ`
- `m1_all_full__between_answers__icon_index_mode_order`:
  - `WIEBDIAUVBAPEUASDNUHYLM`

### Practical conclusion from this pass
- This pass narrowed the frontier mechanically, but did **not** produce a self-decoding middle-part string.
- The remaining blockers are now explicit:
  1. unresolved Stage 1 answers inside M1 (`10,11,12,24,25,36,38,46`),
  2. uncertain mapping for part of `ROAMY RESULTS` to non-boat icon-index rows,
  3. missing instruction for which Roamy ordering/subset to apply.

## Source anchors
- `memory-bank/raw/trips-by-car.html`
- `memory-bank/raw/trips-by-horse.html`
- `memory-bank/raw/trips-by-plane.html`
- `memory-bank/raw/trips-by-boat.html`
- `memory-bank/raw/mrbeast-salesforce-home.html`
- `memory-bank/parsed/salesforce-hints.md`
- `memory-bank/parsed/stage1-delfinadap-51.tsv`
- `memory-bank/parsed/stage2-delfinadap-locations.tsv`
- `memory-bank/raw/beast-world-home.html`
- `memory-bank/raw/beast-world-lander.html`
