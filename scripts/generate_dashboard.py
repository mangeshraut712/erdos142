#!/usr/bin/env python3
"""Generate the interactive Erdős 142 Research Dashboard (docs/dashboard.html).

Reads checkpoint data, verification result artifacts, and theorem catalogs
to generate a self-contained, dependency-free interactive HTML5 dashboard.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.evidence import results


def build_dashboard_html() -> str:
    # 1. Load latest checkpoint
    checkpoint_paths = sorted((ROOT / "checkpoints").glob("AUTONOMOUS_CHECKPOINT_*.json"))
    cp_data = json.loads(checkpoint_paths[-1].read_text(encoding="utf-8"))
    tracked_hashes = len(cp_data["file_sha256"])
    table = ROOT / "verification/results/OFFICIAL142_CUTOFFS_20261212.json"
    runs = json.loads(table.read_text(encoding="utf-8"))["runs"]
    intervals = {k: [[x + 1 for x in row["extremizer"]] for row in rows]
                 for k, rows in runs.items()}
    results_list = results(ROOT)
    total_checks = sum(row["checks"] or 0 for row in results_list)
    results_list.sort(key=lambda row: (row["date"], row["name"]), reverse=True)
    results_json = json.dumps(results_list).replace("<", r"\u003c")

    html = f"""<!DOCTYPE html>
<!-- SPDX-License-Identifier: Apache-2.0 -->
<!-- Copyright 2026 Mangesh Raut -->
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Erdős 142 — Research Program &amp; Obstruction Dashboard</title>
  <style>
    :root {{
      --bg: #f5f5f7;
      --card-bg: rgba(255, 255, 255, 0.88);
      --card-border: rgba(0, 0, 0, 0.08);
      --ink: #1d1d1f;
      --muted: #6e6e73;
      --apple-blue: #0071e3;
      --blue-subtle: rgba(0, 113, 227, 0.08);
      --green: #248a3d;
      --green-bg: #e4f6e8;
      --amber: #9a6700;
      --amber-bg: #fff4d6;
      --red: #ff3b30;
      --red-bg: #ffe5e5;
      --radius: 18px;
      --shadow: 0 4px 24px rgba(0, 0, 0, 0.05);
      --font: -apple-system, BlinkMacSystemFont, "SF Pro Text", "SF Pro Display", "Segoe UI", Roboto, Helvetica, Arial, sans-serif;
      --mono: "SF Mono", ui-monospace, Menlo, Consolas, monospace;
    }}
    @media (prefers-color-scheme: dark) {{
      :root {{
        --bg: #000000;
        --card-bg: rgba(28, 28, 30, 0.85);
        --card-border: rgba(255, 255, 255, 0.12);
        --ink: #f5f5f7;
        --muted: #aeadba;
        --apple-blue: #69b6ff;
        --blue-subtle: rgba(0, 113, 227, 0.2);
        --green: #30d158;
        --green-bg: rgba(48, 209, 88, 0.15);
        --amber: #ffd60a;
        --amber-bg: rgba(255, 214, 10, 0.15);
        --red: #ff453a;
        --red-bg: rgba(255, 69, 58, 0.15);
        --shadow: 0 8px 32px rgba(0, 0, 0, 0.35);
      }}
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      background: var(--bg);
      color: var(--ink);
      font-family: var(--font);
      -webkit-font-smoothing: antialiased;
      line-height: 1.5;
      padding: 32px 24px 64px;
    }}
    .container {{
      max-width: 1280px;
      margin: 0 auto;
    }}
    header {{
      margin-bottom: 32px;
      display: flex;
      flex-direction: column;
      gap: 12px;
    }}
    .badge-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 10px;
      align-items: center;
    }}
    .pill {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 6px 14px;
      border-radius: 999px;
      font-size: 13px;
      font-weight: 600;
      letter-spacing: -0.01em;
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      backdrop-filter: blur(20px);
    }}
    .pill.open {{ background: var(--amber-bg); color: var(--amber); border-color: transparent; }}
    .pill.pass {{ background: var(--green-bg); color: var(--green); border-color: transparent; }}
    .pill.alert {{ background: var(--red-bg); color: var(--red); border-color: transparent; }}
    .pill .dot {{ width: 8px; height: 8px; border-radius: 50%; background: currentColor; }}
    h1 {{
      font-size: 40px;
      font-weight: 700;
      letter-spacing: -0.03em;
      line-height: 1.15;
    }}
    .subtitle {{
      font-size: 19px;
      color: var(--muted);
      max-width: 860px;
      line-height: 1.45;
    }}
    .nav-bar {{
      display: flex;
      gap: 16px;
      margin-top: 6px;
      flex-wrap: wrap;
    }}
    .nav-bar a {{
      color: var(--apple-blue);
      text-decoration: none;
      font-size: 14px;
      font-weight: 500;
    }}
    .nav-bar a:hover {{ text-decoration: underline; }}
    .stats-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 16px;
      margin-bottom: 32px;
    }}
    .stat-card {{
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: var(--radius);
      padding: 20px 24px;
      box-shadow: var(--shadow);
      backdrop-filter: blur(20px);
    }}
    .stat-card b {{
      display: block;
      font-size: 32px;
      font-weight: 700;
      letter-spacing: -0.03em;
      color: var(--ink);
    }}
    .stat-card span {{
      font-size: 13px;
      color: var(--muted);
      text-transform: uppercase;
      letter-spacing: 0.05em;
      font-weight: 600;
    }}
    .section-title {{
      font-size: 22px;
      font-weight: 650;
      letter-spacing: -0.02em;
      margin: 36px 0 16px;
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    .card {{
      background: var(--card-bg);
      border: 1px solid var(--card-border);
      border-radius: var(--radius);
      padding: 28px;
      box-shadow: var(--shadow);
      backdrop-filter: blur(20px);
      margin-bottom: 24px;
    }}
    /* Obstruction Pipeline Diagram */
    .pipeline-wrapper {{
      display: flex;
      flex-direction: column;
      gap: 16px;
      margin: 12px 0 20px;
    }}
    .pipeline-row {{
      display: flex;
      align-items: center;
      gap: 12px;
      overflow-x: auto;
      padding: 8px 4px;
    }}
    .p-node {{
      flex: 1;
      min-width: 170px;
      background: var(--bg);
      border: 1px solid var(--card-border);
      border-radius: 12px;
      padding: 14px 16px;
      cursor: pointer;
      transition: all 0.2s ease;
    }}
    .p-node:hover, .p-node.active {{
      border-color: var(--apple-blue);
      box-shadow: 0 0 0 2px var(--blue-subtle);
    }}
    .p-node.obstruction {{
      border-color: var(--red);
      background: var(--red-bg);
    }}
    .p-node h4 {{
      font-size: 14px;
      font-weight: 650;
      margin-bottom: 4px;
    }}
    .p-node p {{
      font-size: 12px;
      color: var(--muted);
      line-height: 1.35;
    }}
    .p-arrow {{
      color: var(--muted);
      font-size: 18px;
      font-weight: bold;
      user-select: none;
    }}
    .detail-box {{
      background: var(--bg);
      border: 1px solid var(--card-border);
      border-radius: 12px;
      padding: 18px 20px;
      font-size: 14px;
      line-height: 1.5;
    }}
    .detail-box code {{
      font-family: var(--mono);
      background: rgba(125, 125, 125, 0.15);
      padding: 2px 6px;
      border-radius: 4px;
      font-size: 13px;
    }}
    /* Calculator */
    .calc-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 24px;
    }}
    @media (max-width: 768px) {{
      .calc-grid {{ grid-template-columns: minmax(0,1fr); }}
    }}
    .control-group {{
      margin-bottom: 16px;
    }}
    .control-group label {{
      display: flex;
      justify-content: space-between;
      font-size: 13px;
      font-weight: 600;
      margin-bottom: 6px;
    }}
    input[type=range] {{
      width: 100%;
      accent-color: var(--apple-blue);
    }}
    .calc-results {{
      display: flex;
      flex-direction: column;
      gap: 12px;
      background: var(--bg);
      border: 1px solid var(--card-border);
      border-radius: 12px;
      padding: 18px;
    }}
    .calc-row {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 8px;
      border-bottom: 1px solid var(--card-border);
      font-size: 14px;
    }}
    .calc-row:last-child {{ border-bottom: none; padding-bottom: 0; }}
    .calc-val {{
      font-family: var(--mono);
      font-weight: 600;
      color: var(--apple-blue);
    }}
    /* Verifier Matrix */
    .table-container {{
      overflow-x: auto;
      margin-top: 12px;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 13px;
      text-align: left;
    }}
    th {{
      padding: 10px 14px;
      border-bottom: 2px solid var(--card-border);
      font-size: 12px;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.05em;
      color: var(--muted);
    }}
    td {{
      padding: 12px 14px;
      border-bottom: 1px solid var(--card-border);
      font-family: var(--font);
    }}
    td.mono {{ font-family: var(--mono); }}
    tr:hover td {{ background: var(--blue-subtle); }}

    .pill {{ overflow-wrap: anywhere; max-width: 100%; }}
    td:first-child {{ max-width: 24rem; overflow-wrap: anywhere; }}
    td:last-child {{ min-width: 18rem; }}
    td a {{ color: var(--apple-blue); }}
    @media (max-width: 600px) {{
      body {{ padding: 20px 16px; }}
      .nav-bar {{ gap: 8px 14px; }}
      h1 {{ font-size: 32px; }}
      .card {{ padding: 16px; }}
    }}
    .interval-controls {{ display: flex; align-items: center; flex-wrap: wrap; gap: 12px 20px; }}
    .interval-controls select {{ font: inherit; color: inherit; background: var(--bg); padding: 3px 10px; border-radius: 6px; }}
    #interval-length {{ flex: 1; min-width: 130px; accent-color: var(--apple-blue); }}
    #interval-points {{ display: flex; flex-wrap: wrap; gap: 5px; margin: 20px 0 14px; }}
    #interval-points span {{ display: grid; place-items: center; width: 34px; height: 34px; font: 14px var(--mono); border-radius: 7px; background: var(--bg); color: var(--muted); }}
    #interval-points .chosen {{ background: #0960b5; color: white; font-weight: bold; }}
    .interval-caption {{ margin-top: 6px; color: var(--muted); font-size: 14px; }}
    .interval-caption a {{ color: var(--apple-blue); }}
    .search-input {{
      padding: 8px 14px;
      border-radius: 10px;
      border: 1px solid var(--card-border);
      background: var(--bg);
      color: var(--ink);
      font-size: 14px;
      width: 100%;
      max-width: 340px;
      margin-bottom: 12px;
    }}
  </style>
</head>
<body>
  <div class="container">
    <header>
      <div class="badge-row">
        <span class="pill pass"><span class="dot"></span> Local bound proved externally</span>
        <span class="pill open"><span class="dot"></span> Official #142 open</span>
        <span class="pill open"><span class="dot"></span> Independent proof open</span>
        <span class="pill"><span class="dot"></span> {cp_data["checkpoint_date"]}</span>
      </div>
      <h1>Erdős 142 Research Dashboard</h1>
      <p class="subtitle">
        How many integers can we keep in an interval without making an arithmetic progression of length <em>k</em>? Explore finite examples and the gap between the proposed bounds.
      </p>
      <div class="nav-bar">
        <a href="https://github.com/mangeshraut712/erdos142">GitHub Repository</a>
        <a href="STUDY.md">Study guide</a>
        <a href="../output/pdf/envelopes.pdf">Construction PDF</a>
        <a href="../output/pdf/powers.pdf">Upper estimate PDF</a>
        <a href="../output/pdf/window.pdf">Density windows PDF</a>
        <a href="../OPEN_LEMMAS.md">Open Lemmas</a>
        <a href="../PROOF_DEPENDENCIES.md">Proof Dependencies</a>
        <a href="audits/LOCAL_TARGET_20261211.md">External bound</a>
      </div>
    </header>

    <h2 class="section-title">Explore progression-free sets</h2>
    <section class="card" aria-label="Interval explorer">
      <div class="interval-controls">
        <label>Progression length <em>k</em>
          <select id="progression-length"><option>3</option><option>4</option><option>5</option></select>
        </label>
        <label for="interval-length">Interval size <em>N</em> = <strong id="length-label">9</strong></label>
        <input type="range" id="interval-length" min="1" max="125" value="9">
      </div>
      <div id="interval-points" role="img"></div>
      <strong id="interval-summary" aria-live="polite"></strong>
      <p class="interval-caption">Blue positions form the selected set. <span id="interval-scope"></span>
      <a href="../verification/results/OFFICIAL142_CUTOFFS_20261212.json">Source records</a></p>
    </section>

    <div class="stats-grid">
      <div class="stat-card">
        <b>{total_checks:,}</b>
        <span>Finite checks reported in artifacts</span>
      </div>
      <div class="stat-card">
        <b>{tracked_hashes}</b>
        <span>Tracked File SHA-256 Digests</span>
      </div>
      <div class="stat-card">
        <b>{len(results_list)}</b>
        <span>Archived result files</span>
      </div>
    </div>

    <h2 class="section-title">The notebook’s independent proof attempt</h2>
    <div class="card">
      <div class="pipeline-wrapper">
        <div class="pipeline-row">
          <div class="p-node" onclick="showNode('p1')">
            <h4>1. Host Progression</h4>
            <p>Cyclic 4-AP-free set A in Bohr host &Omega;</p>
          </div>
          <span class="p-arrow">&rarr;</span>
          <div class="p-node" onclick="showNode('p2')">
            <h4>2. Harmonic Frame</h4>
            <p>Quadratic phase frame &amp; tent weight w</p>
          </div>
          <span class="p-arrow">&rarr;</span>
          <div class="p-node obstruction" onclick="showNode('p3')">
            <h4>3. Operator K [OBSTRUCTION]</h4>
            <p>Hole annihilation: B(v)K(v,c) &equiv; 0</p>
          </div>
          <span class="p-arrow">&rarr;</span>
          <div class="p-node obstruction" onclick="showNode('p4')">
            <h4>4. Decoupling [CEILING]</h4>
            <p>&lang;u, Kf&rang; = -a&lang;g, f&rang; ceiling 6a<sup>3/2</sup></p>
          </div>
          <span class="p-arrow">&rarr;</span>
          <div class="p-node" onclick="showNode('p5')">
            <h4>5. Phase selection</h4>
            <p>Uniform gain on eligible hosts remains open</p>
          </div>
        </div>
        <div id="pipeline-detail" class="detail-box">
          Click any step above to inspect its exact mathematical formulation, proved theorems, and active obstruction boundary.
        </div>
      </div>
    </div>

    <h2 class="section-title">Interactive Bound &amp; Ceiling Explorer</h2>
    <div class="card">
      <div class="calc-grid">
        <div>
          <h3 style="font-size: 16px; margin-bottom: 14px;">Adjust Host Parameters</h3>
          <div class="control-group">
            <label><span>Density (a):</span> <span id="lbl-a">0.080</span></label>
            <input type="range" id="range-a" min="0.005" max="0.35" step="0.005" value="0.08">
          </div>
          <div class="control-group">
            <label><span>Bohr Host Weight (w):</span> <span id="lbl-w">0.45</span></label>
            <input type="range" id="range-w" min="0.05" max="0.95" step="0.05" value="0.45">
          </div>
          <div class="control-group">
            <label><span>Group Modulus (p):</span> <span id="lbl-p">53</span></label>
            <input type="range" id="range-p" min="11" max="199" step="2" value="53">
          </div>
        </div>
        <div class="calc-results">
          <h3 style="font-size: 15px; margin-bottom: 6px;">Proved Analytical Ceilings</h3>
          <div class="calc-row">
            <span>Bilinear Pair Ceiling (|&lang;&psi;, Kf&rang;| &le; 6wa<sup>3/2</sup>)</span>
            <span class="calc-val" id="val-ceiling">0.0611</span>
          </div>
          <div class="calc-row">
            <span>Operator Norm Bound (||K|| &le; &radic;(72aw/p))</span>
            <span class="calc-val" id="val-norm">0.2210</span>
          </div>
          <div class="calc-row">
            <span>Max Completion Degree (q(v) &le; 2aw)</span>
            <span class="calc-val" id="val-deg">0.0720</span>
          </div>
          <div class="calc-row">
            <span>Balanced indicator energy (U = wa(1 &minus; a))</span>
            <span class="calc-val" id="val-energy">0.033120</span>
          </div>
          <div class="calc-row">
            <span>Bound on |&lang;&psi;, Kf&rang;| / a<sup>3/2</sup> for bounded inputs</span>
            <span class="calc-val" id="val-ratio">2.70</span>
          </div>
        </div>
      </div>
    </div>

    <h2 class="section-title">Historical verifier results</h2>
    <div class="card">
      <input type="text" id="filter-input" class="search-input" placeholder="Search verifier name or keyword..." aria-label="Filter by date, scope, name or status" oninput="filterTable()">
      <div class="table-container">
        <table id="verifier-table">
          <thead>
            <tr>
              <th>Verifier Artifact</th>
              <th>Status</th>
              <th>Date</th>
              <th>Assertions</th>
              <th>Mathematical Scope</th>
            </tr>
          </thead>
          <tbody id="table-body">
          </tbody>
        </table>
      </div>
    </div>
  </div>

  <script>
    const intervals = {json.dumps(intervals)};
    const progression = document.getElementById("progression-length");
    const lengthInput = document.getElementById("interval-length");
    function showInterval() {{
      const k = Number(progression.value);
      const rows = intervals[k];
      lengthInput.max = rows.length;
      const n = Number(lengthInput.value);
      document.getElementById("length-label").textContent = n;
      const chosen = new Set(rows[n - 1]);
      const points = document.getElementById("interval-points");
      points.replaceChildren();
      for (let i = 1; i <= n; i++) {{
        const point = document.createElement("span");
        point.textContent = i;
        if (chosen.has(i)) point.className = "chosen";
        points.append(point);
      }}
      document.getElementById("interval-summary").textContent =
        chosen.size + " of " + n + " positions selected (" + (100 * chosen.size / n).toFixed(1) + "%).";
      points.setAttribute("aria-label", Array.from(chosen).join(", "));
      document.getElementById("interval-scope").textContent = n <= 16
        ? "The Python checker independently verifies optimality for this interval."
        : "The Python checker verifies the witness. Optimality here relies on the recorded search.";
    }}
    progression.addEventListener("change", showInterval);
    lengthInput.addEventListener("input", showInterval);
    showInterval();

    const verifierData = {results_json};

    const hosted = location.protocol === "https:" || location.protocol === "http:";
    const repo = "https://github.com/mangeshraut712/erdos142/blob/main/";
    function populateTable(items) {{
      const tbody = document.getElementById("table-body");
      tbody.replaceChildren();
      for (const r of items) {{
        const row = tbody.insertRow();
        const link = document.createElement("a");
        link.href = (hosted ? repo : "../") + "verification/results/" + encodeURIComponent(r.name) + ".json";
        link.textContent = r.name;
        row.insertCell().append(link);
        const status = row.insertCell();
        status.textContent = r.status;
        if (r.status === "passed") status.style.color = "var(--green)";
        row.insertCell().textContent = r.date;
        row.insertCell().textContent = r.checks == null ? "—" : r.checks.toLocaleString();
        row.insertCell().textContent = r.scope;
      }}
    }}

    function filterTable() {{
      const q = document.getElementById("filter-input").value.toLowerCase();
      const filtered = verifierData.filter(r => [r.name, r.scope, r.status, r.date].some(v => v.toLowerCase().includes(q)));
      populateTable(filtered);
    }}

    const nodeDetails = {{
      p1: "<strong>Step 1: Host Progression Setting.</strong> Let A &sub; Z_p be cyclically 4-AP-free, localized to an approximate Bohr host &Omega; with density a = |A &cap; &Omega;| / |&Omega;| and indicator u = 1_A - a 1_&Omega;.",
      p2: "<strong>Step 2: Quadratic Frame Certificate.</strong> Frame certificate |&lang;u, &phi;&rang;| with tent weight w(x, h). Retains exact cubic terms and authentic diagonals.",
      p3: "<strong>Step 3: Pointwise Hole Annihilation (PC24 / MS24).</strong> B(v) K(v, c) &equiv; 0. Any extension vertex v with occupied pair c &sub; A must be outside A, otherwise four occupied points form a forbidden 4-AP.",
      p4: "<strong>Step 4: Spatial Decoupling &amp; Bilinear Ceiling (BP24).</strong> Because B(v) = 0 on row support of K, u(v) = -a identically. This forces &lang;u, Kf&rang; = -a &lang;g, f&rang;, establishing |E[&psi; Kf]| &le; 6w a^(3/2) &le; 6 a^(3/2). The ratio stays bounded for inputs of magnitude at most one.",
      p5: "<strong>Phase selection remains open.</strong> Low completion mean gives an increment for every fixed number of linear constraints. Uniform phase selection on general mixed hosts remains open."
    }};

    function showNode(id) {{
      document.getElementById("pipeline-detail").innerHTML = nodeDetails[id] || "";
    }}

    function updateCalc() {{
      const a = parseFloat(document.getElementById("range-a").value);
      const w = parseFloat(document.getElementById("range-w").value);
      const p = parseFloat(document.getElementById("range-p").value);

      document.getElementById("lbl-a").innerText = a.toFixed(3);
      document.getElementById("lbl-w").innerText = w.toFixed(2);
      document.getElementById("lbl-p").innerText = p.toFixed(0);

      const ceiling = 6 * w * Math.pow(a, 1.5);
      const norm = Math.sqrt((72 * a * w) / p);
      const deg = 2 * a * w;
      const energy = w * a * (1 - a);

      document.getElementById("val-ceiling").innerText = ceiling.toFixed(4);
      document.getElementById("val-norm").innerText = norm.toFixed(4);
      document.getElementById("val-deg").innerText = deg.toFixed(4);
      document.getElementById("val-energy").innerText = energy.toFixed(6);
      document.getElementById("val-ratio").innerText = (6 * w).toFixed(2);
    }}

    document.getElementById("range-a").addEventListener("input", updateCalc);
    document.getElementById("range-w").addEventListener("input", updateCalc);
    document.getElementById("range-p").addEventListener("input", updateCalc);

    document.querySelectorAll(".p-node").forEach(node => {{
      node.tabIndex = 0;
      node.setAttribute("role", "button");
      node.addEventListener("keydown", event => {{
        if (event.key === "Enter" || event.key === " ") {{
          event.preventDefault();
          node.click();
        }}
      }});
    }});
    // GitHub Pages serves docs/ only. Preserve relative file links for local readers.
    if (hosted) {{
      for (const link of document.querySelectorAll("a[href]")) {{
        const target = link.getAttribute("href");
        if (target.startsWith("../")) link.href = repo + target.slice(3);
        else if (target.endsWith(".md") && !target.includes(":")) link.href = repo + "docs/" + target;
      }}
    }}
    populateTable(verifierData);
    updateCalc();
  </script>
</body>
</html>
"""
    return html


def main() -> int:
    html_content = build_dashboard_html()
    out_path = ROOT / "docs/dashboard.html"
    out_path.write_text(html_content, encoding="utf-8")
    print(f"Generated dashboard: {out_path} ({len(html_content):,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
