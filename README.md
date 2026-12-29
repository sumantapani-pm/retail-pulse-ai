# RetailPulse AI

Phase 1 Problem Discovery, Research Spec & Interactive Ops Recovery Simulator for B2B Distribution

**[Live Playground](https://sumantapani-pm.github.io/retail-pulse-ai/)** | **[RupeeRisk Ops Repo](https://github.com/sumantapani-pm/distributor-ops-command-center)** | **[Live WBR Dashboard](https://sumantapani-pm.github.io/distributor-ops-command-center/)** | **[Discovery-to-MVP Case Study](docs/DISCOVERY_TO_MVP_CASE_STUDY.md)**

*Disclosure: Built on synthetic data (`Helio Retail Systems` in Phase 2 and a 1,000-row synthetic sample CSV in Phase 1). Zero proprietary employer or customer records are used. All simulator upside outputs are modeled linear estimates, not historical results.*

Indian B2B distributors rarely lose revenue overnight. It erodes across delayed replenishment, unmonitored stockouts, aging inventory, and silent account churn. **RetailPulse AI** started as the Phase 1 problem framing, research write-up, and churn dataset check; that discovery directly produced the working Phase 2 prototype **[RupeeRisk Ops](https://github.com/sumantapani-pm/distributor-ops-command-center)**, backed by a 171,026-row synthetic retail star schema and human-reviewed triage queue.

**Phase 1 Assets:** `RESEARCH PAPER-Retail_Pulse.pdf` · `AWS_Clean_Upload.csv` · Standalone HTML/JS Recovery Simulator (`index.html`) · Case Study (`docs/DISCOVERY_TO_MVP_CASE_STUDY.md`)

---

## Context & My Role

I have spent 11+ years working in Indian retail, telecom, and distributor operations, running territories, distributor networks, and store teams. My strength sits on the business and operations side: framing the right problem, defining practical metrics, checking business logic, and designing weekly review workflows that teams actually use. I led those areas across this project family, with AI-assisted coding used to build the scripts and web pages. All numbers come from synthetic data (`Helio Retail Systems`), with zero employer or customer records used.

---

## Phase 1 Baseline: Honest `AWS_Clean_Upload.csv` Scan

Direct scan of the untouched Phase 1 sample dataset (`AWS_Clean_Upload.csv`, prepared for initial no-code churn exploration):

| Attribute | Exact Value | Notes |
| :--- | ---: | :--- |
| **Rows** | `1,000` | Unique IDs `RET_0001` through `RET_1000` |
| **Columns** | `5` | `RetailerID`, `DaysSinceLastOrder`, `AvgOrderValue`, `TotalOrders`, `Churned_YesNo` |
| **Churned Share** | `52.0%` | `520` churned (`1`) vs. `480` retained (`0`) |
| **Avg Days Since Last Order** | `90.3` | Min `0`, median `93.0`, max `179` days |
| **Avg Order Value (AOV)** | `1,036.31` | Min `50.46`, median `1,066.95`, max `1,998.74` (unitless sample scale) |
| **Avg Total Orders** | `247.9` | Min `1`, median `242.5`, max `499` orders |

**Operational limitation learned in Phase 1:** A flat 5-column retailer table cannot separate stockout-driven lost sales from demand slowdown, carrier damage, or aging freezes. That gap motivated the normalized multi-fact star schema and SKU-distributor triage layer built in Phase 2.

---

## Phase 1 to Phase 2 Mapping (`retail-pulse-ai` to `RupeeRisk Ops`)

Rather than replacing a distributor's existing accounting platform, the product hypothesis focuses on a lightweight operational intelligence layer that turns exported logs into weekly triage decisions with explicit human sign-off.

| Discovery Track (Phase 1) | Shipped in RupeeRisk Ops (Phase 2) | Verified FY26 Evidence (`Helio Retail Systems`) |
| :--- | :--- | :--- |
| Flat `1,000`-row retailer sample | Normalized 52-week star schema (4 dims, 5 facts) | `171,026` rows, `INR 223.85 Cr` net sell-through, `381,118` units sold |
| Generic availability blind spot | Stockout rate split by seasonal peak vs. baseline | `9.20%` FY26 stockout rate (`29.04%` Festive W42–46 vs. `7.08%` non-festive) |
| Replenishment SLA tracking | PO fill rate and OTIF tracking across 13,772 POs | `94.86%` PO fill rate, `75.56%` OTIF rate |
| Field execution impact hypothesis | Promoter demo-to-sale funnel linked to OOS bands | `40.89%` overall conversion; `-14.02 pp` drop at 3+ OOS (`43.97%` -> `39.85%` -> `29.95%`) |
| Return & damage tracking | Reason-coded RMA diagnostics & lane clusters | `2.85%` return rate; `140` `SH-104` transit-damaged units led by `D05 Kaveri Trade Hub` |
| Dead-stock / aging risk | Weekly 90+d aging alert view with cost tracking | `INR 12.12 L` in 90+d aging stock at W52 (450 units across `D02` and `D13`) |
| Automated alert fatigue risk | Ranked W52 triage queue with HITL gate | `PA-101`, `PC-103`, `PC-108` flagged; all draft actions held at `PENDING_REVIEW` |

---

## Interactive Recovery Simulator (`index.html`)

The root GitHub Pages app at **[sumantapani-pm.github.io/retail-pulse-ai](https://sumantapani-pm.github.io/retail-pulse-ai/)** embeds the exact SQL-aggregated JSON exported by RupeeRisk Ops (`bi/dashboard_compact.json`) with zero external dependencies and zero backend calls:

- Filter by **Region** (`All`, `Central`, `East`, `North`, `South`, `West`) and **Period** (`Full FY26`, `Festive W42-46`, `Non-Festive`).
- Test **Stockout Reduction** (`0%` to `50%`) and **Return Reduction** (`0%` to `50%`) levers using transparent linear formulas computed directly from verified lost units, average unit price, and verified `return_value`.
- Sort the **Distributor Focus** table across stockout rate, fill rate, OTIF, lost units, revenue, returns, and demo-to-sale conversion.
- Copy a structured simulation brief in one click via **Copy Simulation Note**.
- Review the clearly separated **Phase 1 `AWS_Clean_Upload.csv` baseline** card without mixing sample scales with FY26 INR figures.

---

## Repository Contents & History Note

- `index.html` — Standalone light-theme interactive ops & recovery simulator served on GitHub Pages.
- `docs/DISCOVERY_TO_MVP_CASE_STUDY.md` — 1-page GitHub/Notion-ready case study covering problem framing, KPI design, verified Phase 2 findings, HITL guardrails, and modeled benchmarks.
- `AWS_Clean_Upload.csv` — Original untouched Phase 1 sample dataset (`1,000` rows, `5` columns).
- `RESEARCH PAPER-Retail_Pulse.pdf` — Original untouched Phase 1 research paper.
- **PR #1 note:** PR #1 (`product-backbone-v0.1`) is closed without merging as superseded by the shipped RupeeRisk Ops repository; the branch remains available in history for reference.

## Author

**Sumanta Pani** · [LinkedIn](https://www.linkedin.com/in/sumantapani-pm) · sumantapn89@gmail.com
