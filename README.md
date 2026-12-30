# RupeeRisk Ops

RetailPulse AI — Phase 1 Discovery & Interactive Ops & Recovery Simulator (Powered by the Shared RupeeRisk Ops Warehouse)

**[Live Playground](https://sumantapani-pm.github.io/retail-pulse-ai/)** | **[Live WBR Dashboard](https://sumantapani-pm.github.io/distributor-ops-command-center/)** | **[Discovery-to-MVP Case Study](docs/DISCOVERY_TO_MVP_CASE_STUDY.md)** | **[RupeeRisk Ops Repo](https://github.com/sumantapani-pm/distributor-ops-command-center)**

Phase 1 Discovery Repo: `sumantapani-pm/retail-pulse-ai` (feeds the shipped Phase 2 engine [`distributor-ops-command-center`](https://github.com/sumantapani-pm/distributor-ops-command-center))

*Disclosure: Built on Helio Retail Systems (100% synthetic data, zero proprietary data); Sumanta Pani owns problem framing, metric definitions, business-logic checks, and operational recommendations, with AI-assisted coding used during build.*

Flat retailer churn exports show who stopped ordering only after recency slips, hiding the upstream stockouts, late purchase orders, aging holds, and transit damage behind the drop. This repository preserves the Phase 1 discovery artifacts (`AWS_Clean_Upload.csv`, `RESEARCH PAPER-Retail_Pulse.pdf`) and ships the standalone **RetailPulse AI | Interactive Ops & Recovery Simulator**, reading directly from `distributor-ops-command-center/bi/dashboard_compact.json` (`171,026` rows, `INR 223.85 Cr` net sell-through revenue, `9.20%` overall stockout rate, and a `14.02 pp` demo-to-sale conversion drop at `3+` OOS SKUs).

**Tech Stack:** Standalone HTML/JS · Inline SVG · Python (Local Verification & Server) · GitHub Pages · Shared JSON Feed (`bi/dashboard_compact.json`)

---

## Context & My Role

I have spent 11+ years working in Indian retail, telecom, and distributor operations, running territories, distributor networks, and store teams. My strength sits on the business and operations side: framing the right problem, defining practical metrics, checking business logic, and designing weekly review workflows that teams actually use. I led those areas across this project family, with AI-assisted coding used to build the scripts and web pages. All numbers come from synthetic data (`Helio Retail Systems`), with zero employer or customer records used.

---

## FY26 Verified Headline Metrics (171,026-Row Synthetic Warehouse)

All shared Phase 2 figures below are loaded live at runtime from [`distributor-ops-command-center/bi/dashboard_compact.json`](https://sumantapani-pm.github.io/distributor-ops-command-center/bi/dashboard_compact.json) (rebuilt deterministically in the RupeeRisk Ops repo via `python3 data/generate_dataset.py` with seed `20261229`).

| Metric | FY26 Value | Context / Breakdown |
| :--- | ---: | :--- |
| **Net Sell-Through Revenue** | **INR 223.85 Cr** | `381,118` units sold across `120` stores (`INR 92.17 Cr` gross margin) |
| **Overall Stockout Rate** | **9.20%** | **29.04%** Festive Peak (W42-W46) vs. **7.08%** non-festive |
| **PO Fill Rate** | **94.86%** | `13,772` distributor purchase orders (`92.00%` Festive W42-W46) |
| **OTIF Rate** | **75.56%** | `70.41%` Festive W42-W46; avg PO delay `1.06` days |
| **Demo-to-Sale Conversion** | **40.89%** | **14.02 pp drop at 3+ OOS SKUs** (`43.97%` -> `39.85%` -> `29.95%`) |
| **Store Return Rate** | **2.85%** | `9,247` RMA events (`10,878` units, `INR 6.30 Cr` value) |
| **90+d Aging Inventory (W52)** | **INR 12.12 L** | `450` units across `24` SKU-distributor pairs (`D02` and `D13`) |
| **Transit Damage Cluster** | **140 units** | `SH-104 GlideBot Vac S3` network-wide transit damage, led by `D05 Kaveri Trade Hub` (`72` units damaged + `44` packaging issues) |

**Phase 1 Baseline (`AWS_Clean_Upload.csv`, `1,000` rows, `5` columns, zero missing values):**

| Phase 1 Metric | Overall (`n = 1,000`) | Retained (`Churned_YesNo = 0`) | Churned (`Churned_YesNo = 1`) |
| :--- | ---: | ---: | ---: |
| **Row Count / Share** | `1,000` (`100.0%`) | `480` (`48.0%`) | `520` (`52.0%`) |
| **Avg `DaysSinceLastOrder`** | `90.3` days (range `0`-`179`, median `93.0`) | `43.6` days | `133.4` days |
| **Avg `AvgOrderValue`** | `1,036.31` (range `50.46`-`1,998.74`, median `1,066.96`) | `1,030.99` | `1,041.21` |
| **Avg `TotalOrders`** | `247.9` (range `1`-`499`, median `242.5`) | `244.8` | `250.9` |

### Key Weekly Business Review Takeaways

1. **Why Phase 1 moved to Phase 2:** In `AWS_Clean_Upload.csv` (`1,000` rows, `52.0%` churned), churn separates almost entirely on `DaysSinceLastOrder` (`133.4` vs. `43.6` days) while `AvgOrderValue` (`1,041.21` vs. `1,030.99`) and `TotalOrders` (`250.9` vs. `244.8`) remain nearly flat, showing why weekly inventory, PO delay, aging, and return context is required.
2. **Availability drives promoter conversion:** Across `19,552` store-category weeks in the shared Phase 2 warehouse, demo-to-sale conversion drops from **43.97%** (`0 OOS`) to **39.85%** (`1-2 OOS`) and **29.95%** (`3+ OOS`), a **14.02 pp** decline.
3. **Festive peaks amplify supply bottlenecks:** During W42-W46, stockout rate quadruples compared to non-festive weeks (`29.04%` vs. `7.08%`) while OTIF slips to `70.41%`, making festive split-PO planning the primary lever modeled in the simulator.
4. **Rules need human review before action:** `PC-108 ScaleIQ Body Analyzer` at `D13 Vindhya Wholesale Grid` logged `24` stockout days despite a `100.0%` PO fill rate after an early aging freeze, while `SH-104 GlideBot Vac S3` drove `140` transit-damaged return units network-wide (`72` at `D05 Kaveri Trade Hub`), pointing to targeted carrier and QA audits instead of blanket markdowns.

---

## Architecture

```text
Phase 1 Preserved Discovery (retail-pulse-ai)
  AWS_Clean_Upload.csv (1,000 rows, 5 cols, 52.0% churned)
  RESEARCH PAPER-Retail_Pulse.pdf (B2B distributor leakage research)
        |
        |  Problem framing carried into Phase 2
        v
Shared Phase 2 Source of Truth (distributor-ops-command-center)
  bi/dashboard_compact.json (171,026 rows, 52 ISO weeks, 36 SKUs, 15 dist., 120 stores)
  Served via GitHub Pages (CORS enabled, HTTP 200, zero duplicated JSON in this repo)
        |
   +----+------------------------------------+
   v                                         v
Interactive Recovery Simulator            Case Study & Phase 1-to-2 Bridge
(index.html, zero CDN, zero backend)      (docs/DISCOVERY_TO_MVP_CASE_STUDY.md)
  Region filter · Period toggle             Exact baseline scan + modeled
  Stockout & Return sliders (0-50%)         before/after benchmarks +
  Sortable 15-distributor table             links to live RupeeRisk Ops WBR
  Copy Simulation Note export
```

---

## Repository Structure

```text
retail-pulse-ai/
├── index.html                           # Standalone light-theme Interactive Ops & Recovery Simulator (GitHub Pages root)
├── README.md                            # Aligned portfolio front page bridging Phase 1 discovery to RupeeRisk Ops
├── AWS_Clean_Upload.csv                 # Preserved Phase 1 flat sample dataset (1,000 rows, untouched)
├── RESEARCH PAPER-Retail_Pulse.pdf      # Preserved Phase 1 discovery research paper (untouched)
└── docs/
    └── DISCOVERY_TO_MVP_CASE_STUDY.md   # 1-page Notion/GitHub-ready case study (modeled benchmarks explicitly labeled)
```

---

## Reproduce Locally (Zero External Python Dependencies)

No generated binaries or duplicate warehouse JSON files are committed here. `index.html` fetches the verified payload directly from `https://sumantapani-pm.github.io/distributor-ops-command-center/bi/dashboard_compact.json` (with a local sibling fallback at `../distributor-ops-command-center/bi/dashboard_compact.json`):

```bash
# 1. Verify Phase 1 CSV baseline (1,000 rows, 52.0% churned, avg 90.3 days, avg 1,036.31 AOV)
python3 -c "import csv, statistics; r=list(csv.DictReader(open('AWS_Clean_Upload.csv', encoding='utf-8-sig'))); print(len(r), round(sum(x['Churned_YesNo']=='1' for x in r)/len(r)*100,1), round(statistics.mean(float(x['DaysSinceLastOrder']) for x in r),1), round(statistics.mean(float(x['AvgOrderValue']) for x in r),2))"

# 2. Run local static server for the simulator playground
python3 -m http.server 8000
# Open http://localhost:8000/

# 3. Check inline JavaScript syntax (requires Node.js)
python3 -c "import re, pathlib; s=re.search(r'<script>(.*)</script>', pathlib.Path('index.html').read_text(), re.S).group(1); pathlib.Path('/tmp/rp_check.js').write_text(s)" && node --check /tmp/rp_check.js && rm -f /tmp/rp_check.js

# 4. Rebuild the upstream 171,026-row warehouse (run inside sibling distributor-ops-command-center repo)
# python3 data/generate_dataset.py && python3 bi/export_dashboard_data.py && python3 tests/verify_pipeline.py
```

---

## Methodology, Ownership & Archive Note

- **Synthetic Data Disclosure:** All warehouse records, distributor names, SKU IDs, and INR figures represent **Helio Retail Systems (100% synthetic data, zero proprietary employer or customer data)**. `AWS_Clean_Upload.csv` is likewise a synthetic discovery sample (`1,000` rows, zero customer records).
- **Ownership & AI Disclosure:** Problem framing, KPI definitions, business-logic checks, and operational recommendations are owned and reviewed by **Sumanta Pani**, with AI-assisted coding used during build. Simulated recovery values inside `index.html` and before/after tables in [`docs/DISCOVERY_TO_MVP_CASE_STUDY.md`](docs/DISCOVERY_TO_MVP_CASE_STUDY.md) are **modeled benchmarks**, not historical employer results.
- **Preserved Phase 1 Artifacts & Author:** `AWS_Clean_Upload.csv` and `RESEARCH PAPER-Retail_Pulse.pdf` remain preserved verbatim for discovery history; do not compare flat Phase 1 sample counts (`1,000` rows) directly against active FY26 RupeeRisk Ops figures (`171,026` rows, `INR 223.85 Cr`). **Sumanta Pani** · [LinkedIn](https://www.linkedin.com/in/sumantapani-pm) · [sumantapn89@gmail.com](mailto:sumantapn89@gmail.com)
