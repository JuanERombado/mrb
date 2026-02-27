from __future__ import annotations

import csv
import html
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OUT_DIR = ROOT / "stage-answers"
OUT_DIR.mkdir(parents=True, exist_ok=True)

STAGE1_TSV = ROOT.parent / "parsed" / "stage1-delfinadap-51.tsv"
STAGE2_TSV = ROOT.parent / "parsed" / "stage2-delfinadap-locations.tsv"

STAGE0_ROWS = [
    {"puzzle": "1", "answer": "EVERY", "status": "Confirmed"},
    {"puzzle": "2", "answer": "CHALLENGE", "status": "Confirmed"},
    {"puzzle": "3", "answer": "LEADS", "status": "Confirmed"},
    {"puzzle": "4", "answer": "TOWARDS [A]", "status": "Partially confirmed"},
    {"puzzle": "5", "answer": "LOCATION", "status": "Confirmed"},
    {"puzzle": "6", "answer": "NAME", "status": "Confirmed"},
    {"puzzle": "7", "answer": "SOMEWHERE", "status": "Confirmed"},
    {"puzzle": "8", "answer": "AROUND [THE]", "status": "Partially confirmed"},
    {"puzzle": "9", "answer": "WORLD", "status": "Confirmed"},
]

STAGE0_SENTENCE = "EVERY CHALLENGE LEADS TOWARD LOCATION NAME SOMEWHERE AROUND WORLD"
STAGE0_META = "MAPUTO (from pinned-comment acrostic: Missing A Playlist? Use This One)"

FRONTIER_STRING = (
    "IN JIMMYS VAULT FIRST PART STICKS ROAMY RESULTS IN BETWEEN "
    "STAGE ONE ANSWER PAIRS LAST PART HE SHOWED AT START"
)


def load_tsv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")
        return list(reader)


def esc(text: str) -> str:
    return html.escape(text or "")


def css() -> str:
    return """
<style>
  :root {
    --bg: #091223;
    --panel: #111f39;
    --panel-2: #0d1a31;
    --line: #2a4168;
    --text: #e8eef9;
    --muted: #9fb2d1;
    --accent: #4ec3ff;
    --good: #38d07d;
    --warn: #ffbf3f;
    --bad: #ff6b6b;
  }
  * { box-sizing: border-box; }
  body {
    margin: 0;
    font-family: "Segoe UI", Tahoma, Arial, sans-serif;
    color: var(--text);
    background: radial-gradient(1200px 700px at 50% -200px, #12264a 10%, #091223 65%);
  }
  .wrap {
    max-width: 1200px;
    margin: 0 auto;
    padding: 16px;
  }
  .head, .card {
    border: 1px solid var(--line);
    border-radius: 12px;
    background: var(--panel);
  }
  .head {
    padding: 14px 16px;
    margin-bottom: 10px;
  }
  h1 {
    margin: 0 0 8px;
    font-size: 1.35rem;
  }
  .sub {
    color: var(--muted);
    font-size: 0.92rem;
  }
  .tabs {
    margin-top: 10px;
    display: flex;
    gap: 8px;
    flex-wrap: wrap;
  }
  .tab {
    text-decoration: none;
    color: var(--muted);
    border: 1px solid var(--line);
    border-radius: 999px;
    padding: 5px 12px;
    background: var(--panel-2);
    font-size: 0.88rem;
  }
  .tab.active {
    color: #04101f;
    border-color: #71d6ff;
    background: linear-gradient(180deg, #66d1ff, #42b9fa);
    font-weight: 600;
  }
  .grid {
    display: grid;
    grid-template-columns: repeat(12, minmax(0, 1fr));
    gap: 10px;
  }
  .col-12 { grid-column: span 12; }
  .col-6 { grid-column: span 6; }
  .col-4 { grid-column: span 4; }
  @media (max-width: 960px) {
    .col-6, .col-4 { grid-column: span 12; }
  }
  .card {
    padding: 12px;
  }
  h2 {
    margin: 0 0 8px;
    font-size: 1.02rem;
    color: #d7e8ff;
  }
  .kpi {
    font-size: 1.65rem;
    font-weight: 700;
    margin: 2px 0 3px;
  }
  .small {
    font-size: 0.88rem;
    color: var(--muted);
    line-height: 1.35;
  }
  .mono {
    font-family: Consolas, "Courier New", monospace;
    font-size: 0.86rem;
  }
  .badge {
    display: inline-block;
    border: 1px solid var(--line);
    border-radius: 999px;
    padding: 3px 8px;
    font-size: 0.78rem;
    color: var(--muted);
    background: var(--panel-2);
  }
  .good { border-color: #1f6f46; color: #b8f8d4; background: #0e2d1e; }
  .warn { border-color: #7e5b1f; color: #ffe1a5; background: #342610; }
  .bad { border-color: #7d2f2f; color: #ffc2c2; background: #321818; }
  table {
    width: 100%;
    border-collapse: collapse;
    font-size: 0.9rem;
  }
  th, td {
    border-bottom: 1px solid #263e63;
    padding: 7px 6px;
    vertical-align: top;
    text-align: left;
  }
  th {
    color: #d8e9ff;
    position: sticky;
    top: 0;
    background: #11213c;
  }
  td {
    color: #deebfa;
  }
  .tblwrap {
    max-height: 64vh;
    overflow: auto;
    border: 1px solid #243a5e;
    border-radius: 10px;
  }
  a {
    color: var(--accent);
    text-decoration: none;
  }
  a:hover { text-decoration: underline; }
  ul { margin: 0; padding-left: 18px; }
  li { margin: 6px 0; line-height: 1.35; }
</style>
""".strip()


def nav(active: str) -> str:
    tabs = [
        ("index.html", "Overview", "overview"),
        ("stage-0.html", "Stage 0", "s0"),
        ("stage-1.html", "Stage 1", "s1"),
        ("stage-2.html", "Stage 2", "s2"),
        ("stage-3-frontier.html", "Stage 3 / Frontier", "s3"),
    ]
    out = ['<div class="tabs">']
    for href, label, key in tabs:
        cls = "tab active" if key == active else "tab"
        out.append(f'<a class="{cls}" href="{href}">{esc(label)}</a>')
    out.append("</div>")
    return "\n".join(out)


def page(title: str, active: str, body: str) -> str:
    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{esc(title)}</title>
  {css()}
</head>
<body>
  <div class="wrap">
    <section class="head">
      <h1>{esc(title)}</h1>
      <div class="sub">MrBeast puzzle workbook generated from local tracked files.</div>
      {nav(active)}
    </section>
    {body}
  </div>
</body>
</html>
"""


def render_table(rows: list[dict[str, str]], columns: list[tuple[str, str]]) -> str:
    out = ['<div class="tblwrap"><table><thead><tr>']
    out.extend([f"<th>{esc(label)}</th>" for _, label in columns])
    out.append("</tr></thead><tbody>")
    for row in rows:
        out.append("<tr>")
        for key, _ in columns:
            out.append(f"<td>{esc(row.get(key, ''))}</td>")
        out.append("</tr>")
    out.append("</tbody></table></div>")
    return "".join(out)


def write(path: Path, text: str) -> None:
    path.write_text(text, encoding="utf-8")


def build_overview(stage1_rows: list[dict[str, str]], stage2_rows: list[dict[str, str]]) -> None:
    s1_solved = sum(1 for r in stage1_rows if "???" not in (r.get("location") or ""))
    s1_total = len(stage1_rows)
    s2_total = len(stage2_rows)
    s2_modes = {}
    for row in stage2_rows:
        mode = (row.get("mode") or "").strip().lower()
        s2_modes[mode] = s2_modes.get(mode, 0) + 1

    body = f"""
<section class="grid">
  <article class="card col-4">
    <h2>Stage 0</h2>
    <div class="kpi">9 / 9</div>
    <div class="small">Playlist phrase entries tracked.</div>
    <div class="small" style="margin-top:8px;"><span class="badge good">Core phrase known</span></div>
  </article>
  <article class="card col-4">
    <h2>Stage 1</h2>
    <div class="kpi">{s1_solved} / {s1_total}</div>
    <div class="small">Known location answers in structured table.</div>
    <div class="small" style="margin-top:8px;"><span class="badge warn">Unknowns remain</span></div>
  </article>
  <article class="card col-4">
    <h2>Stage 2</h2>
    <div class="kpi">{s2_total}</div>
    <div class="small">Beast Travel non-boat destination rows tracked.</div>
    <div class="small mono" style="margin-top:8px;">car={s2_modes.get('car',0)} horse={s2_modes.get('horse',0)} plane={s2_modes.get('plane',0)}</div>
  </article>
  <article class="card col-12">
    <h2>Frontier Focus</h2>
    <div class="mono">{esc(FRONTIER_STRING)}</div>
    <ul style="margin-top:8px;">
      <li>Trips-by-Boat instruction string appears stable across community pulls.</li>
      <li>Trips-by-Roamy currently presents 40 rows x 3 blanks, with row 29 icon substitution.</li>
      <li>Operational interpretation in this workspace: use Roamy outputs with Stage 1 pair structure and geo-line constraints.</li>
    </ul>
  </article>
  <article class="card col-12">
    <h2>Files Used</h2>
    <ul>
      <li><code>memory-bank/analysis/stage0-playlist-answers.tsv</code></li>
      <li><code>memory-bank/parsed/stage1-delfinadap-51.tsv</code></li>
      <li><code>memory-bank/parsed/stage2-delfinadap-locations.tsv</code></li>
      <li><code>memory-bank/raw/pdf_2026-02-25_latest/page-022.txt</code> to <code>page-027.txt</code></li>
      <li><code>memory-bank/analysis/latest-pdf-roamy-review-2026-02-25.md</code></li>
    </ul>
  </article>
</section>
"""
    write(OUT_DIR / "index.html", page("MrBeast Stage Answer Hub", "overview", body))


def build_stage0() -> None:
    columns = [("puzzle", "Puzzle"), ("answer", "Answer"), ("status", "Status")]
    table_html = render_table(STAGE0_ROWS, columns)
    body = f"""
<section class="grid">
  <article class="card col-6">
    <h2>Stage 0 Phrase</h2>
    <div class="mono">{esc(STAGE0_SENTENCE)}</div>
    <div class="small" style="margin-top:8px;">Community wording sometimes includes optional filler words (e.g., "A", "THE"), but this is the stable core phrase.</div>
  </article>
  <article class="card col-6">
    <h2>Stage 0 Meta Output</h2>
    <div class="mono">{esc(STAGE0_META)}</div>
    <div class="small" style="margin-top:8px;">This is the pinned-comment acrostic clue that points into playlist + location structure.</div>
  </article>
  <article class="card col-12">
    <h2>Per-Puzzle Answers (Playlist)</h2>
    {table_html}
    <div class="small" style="margin-top:8px;">
      Source: <code>memory-bank/raw/google-doc-main-latest.txt</code> around lines 4787-4802.
    </div>
  </article>
</section>
"""
    write(OUT_DIR / "stage-0.html", page("Stage 0 Answers", "s0", body))


def build_stage1(stage1_rows: list[dict[str, str]]) -> None:
    columns = [
        ("index", "#"),
        ("category", "Category"),
        ("location", "Location"),
        ("puzzle", "Puzzle / Clue Summary"),
        ("confidence", "Confidence"),
    ]
    table_html = render_table(stage1_rows, columns)
    unknown_rows = [r for r in stage1_rows if "???" in (r.get("location") or "")]
    unknown_idx = ", ".join(r.get("index", "?") for r in unknown_rows) if unknown_rows else "none"

    body = f"""
<section class="grid">
  <article class="card col-4">
    <h2>Coverage</h2>
    <div class="kpi">{len(stage1_rows) - len(unknown_rows)} / {len(stage1_rows)}</div>
    <div class="small">Rows with concrete location text in current table.</div>
  </article>
  <article class="card col-8">
    <h2>Open Stage 1 Slots</h2>
    <div class="mono">{esc(unknown_idx)}</div>
    <div class="small" style="margin-top:8px;">These unresolved slots are still a blocker for deterministic final assembly.</div>
  </article>
  <article class="card col-12">
    <h2>Stage 1 Location Table</h2>
    {table_html}
    <div class="small" style="margin-top:8px;">
      Source: <code>memory-bank/parsed/stage1-delfinadap-51.tsv</code>.
    </div>
  </article>
</section>
"""
    write(OUT_DIR / "stage-1.html", page("Stage 1 Answers", "s1", body))


def build_stage2(stage2_rows: list[dict[str, str]]) -> None:
    columns = [
        ("mode", "Mode"),
        ("destination", "Destination Token"),
        ("caption", "Caption"),
        ("decode_or_w3w", "Decode / W3W"),
        ("location_strong", "Location"),
        ("status", "Status"),
    ]
    table_html = render_table(stage2_rows, columns)

    mode_count = {}
    for row in stage2_rows:
        mode = (row.get("mode") or "").lower()
        mode_count[mode] = mode_count.get(mode, 0) + 1

    body = f"""
<section class="grid">
  <article class="card col-4">
    <h2>Car</h2>
    <div class="kpi">{mode_count.get('car', 0)}</div>
    <div class="small">Trips by Car rows</div>
  </article>
  <article class="card col-4">
    <h2>Horse</h2>
    <div class="kpi">{mode_count.get('horse', 0)}</div>
    <div class="small">Trips by Horse rows</div>
  </article>
  <article class="card col-4">
    <h2>Plane</h2>
    <div class="kpi">{mode_count.get('plane', 0)}</div>
    <div class="small">Trips by Plane rows</div>
  </article>
  <article class="card col-12">
    <h2>Trips by Boat Instruction Output</h2>
    <div class="mono">{esc(FRONTIER_STRING)}</div>
    <div class="small" style="margin-top:8px;">This output is treated as a stage handoff instruction into the frontier solve process.</div>
  </article>
  <article class="card col-12">
    <h2>Stage 2 Non-Boat Rows</h2>
    {table_html}
    <div class="small" style="margin-top:8px;">
      Source: <code>memory-bank/parsed/stage2-delfinadap-locations.tsv</code>.
    </div>
  </article>
</section>
"""
    write(OUT_DIR / "stage-2.html", page("Stage 2 Answers", "s2", body))


def build_stage3_frontier() -> None:
    body = f"""
<section class="grid">
  <article class="card col-12">
    <h2>Current Frontier Instruction</h2>
    <div class="mono">{esc(FRONTIER_STRING)}</div>
  </article>
  <article class="card col-6">
    <h2>Latest PDF Roamy Review</h2>
    <ul>
      <li>Latest attached PDF (`The Mr. Beast Files.pdf`) is 27 pages.</li>
      <li>Roamy-specific text appears around pages 22-27 in local extraction.</li>
      <li>Page 23 contains the Great Circle example:</li>
    </ul>
    <div class="mono">crossword.inputs.cartoon -> Manistee, Michigan; line from Eyjafjallajokull to DeKalb passes within ~10km.</div>
    <div class="small" style="margin-top:8px;">See <code>memory-bank/analysis/latest-pdf-roamy-review-2026-02-25.md</code>.</div>
  </article>
  <article class="card col-6">
    <h2>Google Earth Access Check</h2>
    <ul>
      <li>Shared link is reachable.</li>
      <li>In this environment, Google Earth viewer returns unsupported-device fallback.</li>
      <li>So, I cannot directly inspect your project layers from here.</li>
    </ul>
    <div class="small">Link tested: <a href="https://earth.google.com/earth/d/1Vj3nbivzXcodo7fb6qh0H1mlTndPRIzr?usp=sharing">earth.google.com project</a></div>
  </article>
  <article class="card col-12">
    <h2>3-Image Example Interpretation</h2>
    <ol>
      <li><b>Left image (HB):</b> points to the HaileyBaylee stage clue result: <span class="mono">DEKALB, ILLINOIS</span>.</li>
      <li><b>Middle text image:</b> solves into W3W triple <span class="mono">crossword.inputs.cartoon</span>:
        <span class="mono">CROSSWORD (9), INPUTS (6), CARTOON (7)</span>.
      </li>
      <li><b>Right grid image:</b> references crossword-side location <span class="mono">EYJAFJALLAJOKULL</span>.</li>
    </ol>
    <div class="small">Interpretation: the three points form a geospatial relation where the W3W point lies near/on the great-circle path between two known location endpoints.</div>
  </article>
  <article class="card col-12">
    <h2>How To Solve The 40 Roamy Rows (Practical Process)</h2>
    <ol>
      <li>Freeze a canonical location set: Stage 1 locations + Stage 2 non-boat Roamy outputs.</li>
      <li>Normalize to coordinates for every candidate location (city, region, island names).</li>
      <li>For each row, model 3 slots as an ordered triplet: endpoint A, in-between point B, endpoint C.</li>
      <li>Use great-circle geometry: for each B candidate, rank (A,C) pairs by cross-track distance to B.</li>
      <li>Promote only pairs below a strict distance threshold first (example signal ~10km), then relax gradually.</li>
      <li>Apply uniqueness constraints: each row should resolve to one best triplet, and avoid reusing the exact same pair pattern unless justified.</li>
      <li>Use row 29 as an anchor row: its icon substitution indicates non-text slot behavior; lock its triplet early to calibrate ordering rules.</li>
      <li>Track ambiguities explicitly (top 2-3 triplets per row) instead of forcing single guesses.</li>
      <li>After filling all 40, test extraction operators against the Stage 2 instruction string (insert-between-pairs variants).</li>
      <li>Only promote a final candidate string if it remains stable under minor threshold/ordering perturbations.</li>
    </ol>
    <div class="small">Output format recommendation per row: <span class="mono">row | A | B | C | dist_km | confidence | notes</span>.</div>
  </article>
</section>
"""
    write(OUT_DIR / "stage-3-frontier.html", page("Stage 3 / Frontier", "s3", body))


def build_stage0_tsv() -> None:
    lines = ["puzzle\tanswer\tstatus"]
    for row in STAGE0_ROWS:
        lines.append(f"{row['puzzle']}\t{row['answer']}\t{row['status']}")
    (ROOT / "stage0-playlist-answers.tsv").write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    stage1_rows = load_tsv(STAGE1_TSV)
    stage2_rows = load_tsv(STAGE2_TSV)

    build_stage0_tsv()
    build_overview(stage1_rows, stage2_rows)
    build_stage0()
    build_stage1(stage1_rows)
    build_stage2(stage2_rows)
    build_stage3_frontier()

    print("Wrote stage hub to:", OUT_DIR)


if __name__ == "__main__":
    main()
