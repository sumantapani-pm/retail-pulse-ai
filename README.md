# RetailPulse AI: Problem Discovery & Interactive Ops Simulator

*Phase 1 discovery, synthetic baseline scan, and interactive recovery simulator leading directly to **[RupeeRisk Ops](https://github.com/sumantapani-pm/distributor-ops-command-center)** (`171,026`-row synthetic warehouse, `Helio Retail Systems`).*

**[Live Simulator Playground](https://sumantapani-pm.github.io/retail-pulse-ai/)** | **[Live RupeeRisk Ops WBR](https://sumantapani-pm.github.io/distributor-ops-command-center/)** | **[Discovery-to-MVP Case Study](docs/DISCOVERY_TO_MVP_CASE_STUDY.md)** | **[RupeeRisk Ops Source Repo](https://github.com/sumantapani-pm/distributor-ops-command-center)**

---

## Context & My Role

I have spent 11+ years working in Indian retail, telecom, and distributor operations, running territories, distributor networks, and store teams. My strength sits on the business and operations side: framing the right problem, defining practical metrics, checking business logic, and designing weekly review workflows that teams actually use. I led those areas across this project family, with AI-assisted coding used to build the scripts and web pages. All numbers come from synthetic data (`Helio Retail Systems`), with zero employer or customer records used.

---

## What This Repo Contains

- **[`index.html`](index.html):** Standalone light-theme **RetailPulse AI | Interactive Ops & Recovery Simulator** (zero backend, zero external CDN). Reads directly from `distributor-ops-command-center/bi/dashboard_compact.json` (`171,026` rows, `Helio Retail Systems` synthetic data) for live Region filtering, Festive/Period toggling, Stockout and Return reduction sliders, sortable Distributor Focus diagnostics, and a one-click simulation note export.
- **[`docs/DISCOVERY_TO_MVP_CASE_STUDY.md`](docs/DISCOVERY_TO_MVP_CASE_STUDY.md):** One-page Notion/GitHub-ready summary bridging Phase 1 problem discovery to Phase 2 MVP execution, with before/after impact explicitly labeled as modeled benchmarks.
- **[`AWS_Clean_Upload.csv`](AWS_Clean_Upload.csv):** Preserved Phase 1 flat sample dataset (`1,000` rows) prepared for initial churn exploration.
- **[`RESEARCH PAPER-Retail_Pulse.pdf`](RESEARCH%20PAPER-Retail_Pulse.pdf):** Preserved Phase 1 research write-up on Indian B2B distributor leakage, recovery delays, aging inventory, and retention risk.

---

## Phase 1 Discovery -> Phase 2 RupeeRisk Ops Bridge

| Dimension | Phase 1: RetailPulse AI (Discovery) | Phase 2: RupeeRisk Ops (Shipped MVP) |
| :--- | :--- | :--- |
| **Core Question** | Can a flat CSV flag B2B retailers at risk of silent churn? | Where are stockouts, aging stock, delays, and returns eroding revenue and promoter conversion each week? |
| **Data Source & Scale** | `AWS_Clean_Upload.csv` (`1,000` rows, `5` columns) | `Helio Retail Systems` synthetic star schema (`171,026` rows, `52` ISO weeks, `36` SKUs, `15` distributors, `120` stores) |
| **Data Model** | Single flat table (`RetailerID`, recency, AOV, orders, churn flag) | 4 dimension tables + 5 fact tables + 6 SQL KPI views (PostgreSQL, BigQuery, SQLite mirror) |
| **Key Verified Finding** | `52.0%` churned; recency separates churned (`133.4d`) vs. retained (`43.6d`), while AOV and order counts stay flat | `INR 223.85 Cr` net sell-through; `9.20%` stockout rate (`29.04%` Festive W42-W46); `14.02 pp` demo-to-sale conversion drop at `3+` OOS SKUs |
| **Operational Output** | Research paper + initial churn hypothesis | [Live WBR Dashboard](https://sumantapani-pm.github.io/distributor-ops-command-center/), [Interactive Simulator](https://sumantapani-pm.github.io/retail-pulse-ai/), Week 52 ops brief, and human-reviewed triage queue |
| **Review Control** | Human-led commercial interpretation | Explicit `PENDING_REVIEW -> APPROVED / ESCALATED` human sign-off before any action or email dispatch |

---

## Phase 1 Baseline Scan: `AWS_Clean_Upload.csv`

Exact figures computed directly from the preserved `1,000`-row file (`RET_0001` through `RET_1000`, zero missing values):

| Metric | Overall (`n = 1,000`) | Retained (`Churned_YesNo = 0`) | Churned (`Churned_YesNo = 1`) |
| :--- | ---: | ---: | ---: |
| **Row Count / Share** | `1,000` (`100.0%`) | `480` (`48.0%`) | `520` (`52.0%`) |
| **Avg `DaysSinceLastOrder`** | `90.3` days (range `0`-`179`, median `93.0`) | `43.6` days | `133.4` days |
| **Avg `AvgOrderValue`** | `1,036.31` (range `50.46`-`1,998.74`, median `1,066.96`) | `1,030.99` | `1,041.21` |
| **Avg `TotalOrders`** | `247.9` (range `1`-`499`, median `242.5`) | `244.8` | `250.9` |

**Why Phase 1 moved to Phase 2:** In this flat sample, churn separates almost entirely on `DaysSinceLastOrder` (`133.4` vs. `43.6` days) while `AvgOrderValue` and `TotalOrders` remain nearly identical across both groups. In day-to-day Indian channel operations, a manager needs weekly visibility into *why* orders slow down: shelf stockouts, late purchase orders, aging freezes, or transit damage clusters. Phase 2 models those upstream operational causes directly.

---

## Interactive Playground & Single Source of Truth

The live playground at **[sumantapani-pm.github.io/retail-pulse-ai](https://sumantapani-pm.github.io/retail-pulse-ai/)** does not duplicate or fork the warehouse payload. It reads directly from the verified JSON export served by RupeeRisk Ops:

`https://sumantapani-pm.github.io/distributor-ops-command-center/bi/dashboard_compact.json`

Verified FY26 headline baseline loaded at runtime (`Helio Retail Systems`, Dec 29, 2025 to Dec 27, 2026):
- **Net Sell-Through Revenue:** `INR 223.85 Cr` (`381,118` units sold, `INR 92.17 Cr` gross margin)
- **Overall Stockout Rate:** `9.20%` (`29.04%` Festive W42-W46 vs. `7.08%` non-festive)
- **PO Fill Rate / OTIF:** `94.86%` fill rate (`92.00%` festive) and `75.56%` OTIF (`70.41%` festive)
- **Demo-to-Sale Conversion:** `40.89%` overall (`43.97%` at `0 OOS` vs. `29.95%` at `3+ OOS`)
- **Store Return Rate:** `2.85%` (`10,878` returned units, `INR 6.30 Cr` return value)
- **90+d Aging Inventory (W52):** `INR 12.12 L` concentrated at `D02` and `D13`

---

## Author

**Sumanta Pani** · [LinkedIn](https://www.linkedin.com/in/sumantapani-pm) · [sumantapn89@gmail.com](mailto:sumantapn89@gmail.com)
