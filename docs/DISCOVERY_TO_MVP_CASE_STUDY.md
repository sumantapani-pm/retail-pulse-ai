# Case Study: From RetailPulse AI Discovery to RupeeRisk Ops MVP

> **Disclosure:** All metrics come from synthetic data (`Helio Retail Systems` for Phase 2 and a `1,000`-row synthetic CSV for Phase 1), with zero proprietary employer or customer records used. Business framing, KPI definitions, SQL validation, and workflow design are led by **Sumanta Pani**, with AI-assisted coding used to build the scripts and web pages.  
> **Live Playground:** [sumantapani-pm.github.io/retail-pulse-ai](https://sumantapani-pm.github.io/retail-pulse-ai/) · **RupeeRisk Ops Repo:** [sumantapani-pm/distributor-ops-command-center](https://github.com/sumantapani-pm/distributor-ops-command-center) · **Live WBR Dashboard:** [sumantapani-pm.github.io/distributor-ops-command-center](https://sumantapani-pm.github.io/distributor-ops-command-center/)

---

## 1. Problem Statement

Indian B2B consumer-electronics and retail distributors typically operate on fragmented exports for inventory, purchase orders, store sell-through, field promoter demos, and returns. Treating all stockout flags equally hides where revenue and promoter productivity are actually lost. A missed order on a C-tier accessory carries far less operational cost than a stockout on an A-Hero SKU during Festive peak weeks, and a blanket aging freeze can trigger preventable zero-stock runs.

**Discovery Goal (Phase 1):** Document real distributor pain points (`RESEARCH PAPER-Retail_Pulse.pdf`) and test whether a minimal `1,000`-row churn file (`AWS_Clean_Upload.csv`: `5` columns, `52.0%` churned, avg `90.3` days since last order, avg `1,036.31` AOV) is enough to drive weekly operating decisions.  
**Resulting Pivot (Phase 2):** It was not. Flat churn snapshots flag late symptoms without root causes, so Phase 2 replaced the single table with a normalized 52-week retail star schema (`171,026` rows) and a human-reviewed triage queue (`RupeeRisk Ops`).

---

## 2. Primary User Persona

- **Role:** Regional Supply Chain Lead / National Distribution Ops Manager overseeing 10 to 20 distributors and 100+ retail stores.
- **Cadence:** Weekly Business Review (WBR) every Monday morning, with daily exception checks during festive peaks.
- **Core Job-to-be-Done:** Within 45 minutes, isolate the top 3 to 5 SKU-distributor exceptions by revenue at risk, confirm the root cause (delay, demand spike, transit damage, or premature aging hold), and approve targeted distributor follow-ups.

---

## 3. Non-ERP Operational Layer

Instead of asking channel partners to replace their existing accounting software, the product operates as a read-only analytical layer on top of standard weekly exports:

1. **Ingest:** Inventory snapshots, PO receipts, sell-through transactions, promoter funnel logs, and RMA returns.
2. **Model:** Normalized star schema (4 dimensions, 5 fact tables) feeding 6 deterministic SQL KPI views.
3. **Act:** Light WBR dashboard (`RupeeRisk Ops`), linear upside playground (`RetailPulse AI`), and structured action queue requiring explicit human sign-off.

---

## 4. KPI, SQL & Triage Design Bar

Every metric exposed to reviewers traces back to a verifiable SQL view rather than ad-hoc spreadsheet formulas:

| Metric | Definition | Why It Matters in a WBR |
| :--- | :--- | :--- |
| **Stockout Rate** | `stockout_events / total_sku_dist_pairs` | Separates festive surge stress from steady-state baseline |
| **PO Fill Rate** | `fulfilled_qty / ordered_qty` | Measures supplier completeness on placed orders |
| **OTIF Rate** | `otif_orders / total_pos` | Flags chronic late delivery lanes even when fill rate looks healthy |
| **Demo-to-Sale Conversion** | `converted_units / demo_count` | Connects shelf availability directly to field promoter ROI |
| **Store Return Rate** | `returned_units / sell_through_units` | Isolates carrier damage and packaging clusters from SKU defects |
| **90+d Aging Inventory** | Cost value in `90+d` bucket | Surfaces working-capital overhang before forced markdowns |
| **Composite Risk Score** | Weighted 4-week stockout, cover, revenue-at-risk & fill rate | Ranks exceptions by financial urgency instead of raw alert count |

---

## 5. Verified Phase 2 Findings (`Helio Retail Systems`, FY26)

Computed deterministically from the 52-week `171,026`-row synthetic warehouse:

- **Revenue & Volume Scale:** `INR 223.85 Cr` net sell-through revenue across `381,118` units sold (`120` stores, `15` distributors, `36` SKUs).
- **Festive Peak Amplification:** Overall stockout rate is `9.20%`, jumping to `29.04%` in Festive Peak (`W42–W46`) versus `7.08%` in non-festive weeks. PO fill rate averages `94.86%` (`92.00%` festive), and OTIF averages `75.56%` (`70.41%` festive).
- **Availability Drives Promoter Conversion:** Overall demo-to-sale conversion is `40.89%`. Across `19,552` store-category weeks, conversion drops **`-14.02 pp`** as shelf gaps intensify: **`43.97%`** (`0 OOS`) to **`39.85%`** (`1-2 OOS`) to **`29.95%`** (`3+ OOS`).
- **Return Diagnostics Pinpoint Lane Issues:** Store return rate is `2.85%` (`10,878` units, `INR 6.30 Cr`). `SH-104 GlideBot Vac S3` drives **`140`** transit-damaged units network-wide, led by **`D05 Kaveri Trade Hub`** (`72` transit-damaged + `44` packaging-issue units) — pointing to a carton and carrier audit rather than a blanket markdown.
- **Aging Overhang Concentrated in Two Nodes:** Week 52 `90+d` aging inventory totals **`INR 12.12 L`** (`450` units across 24 SKU-distributor pairs at `D02` and `D13`).
- **Top Week 52 Triage Exceptions:**
  - `ACT-01 (P1)` — **`PA-101`** (`VoltPack 20000mAh PD`, `D12 Brahmaputra Trade Point`): 0 on-hand, 102 in transit, 7.3d avg delay (`Logistics Delay`).
  - `ACT-02 (P1)` — **`PC-103`** (`HydroFloss Oral Jet`, `D02 Aravalli Trade Links`): 9 stockout days (`Forecast Spike`), `INR 2.36 L` 4-week revenue at risk.
  - `ACT-03 (P2)` — **`PC-108`** (`ScaleIQ Body Analyzer`, `D13 Vindhya Wholesale Grid`): 24 stockout days despite `100.0%` PO fill rate due to an automated aging freeze pausing reorders too early.

---

## 6. Human-in-the-Loop (HITL) Guardrails

1. **Pre-aggregated grounding:** Weekly memos and draft distributor notes read only verified SQL-exported JSON aggregates.
2. **No unattended execution:** Every recommended PO buffer, freeze override, and QA email starts in **`PENDING_REVIEW`**. Reviewers edit quantities or copy before recording an explicit **Approve** or **Escalate** decision.
3. **Human judgment for policy collisions:** Cases like `PC-108` show why automated aging holds cannot run unchecked — a human operator must weigh working-capital rules against active stockout loss.
4. **Transparent simulation math:** The live `RetailPulse AI` playground explicitly discloses linear formulas and separates the Phase 1 CSV baseline from FY26 INR figures.

---

## 7. Before vs. After Impact *(Modeled Benchmarks)*

> *Important: Figures below are **modeled benchmarks** derived from the synthetic FY26 dataset and standard multi-tier retail workflows. They are not historical employer results.*

| Operational Dimension | Before (Spreadsheet-Led) | After (RupeeRisk Ops WBR + HITL) | Modeled Benchmark Change |
| :--- | :--- | :--- | :--- |
| **Weekly Triage Prep Time** | ~6–8 hrs manual joins & checks | ~35–45 mins human review & sign-off | ~85% less prep time |
| **Stockout Risk Detection** | 5–7 days post-week close | Next-day Monday refresh | 4–6 days earlier |
| **Festive Peak Stockout Rate** | `29.04%` (`W42–W46` synthetic baseline) | `14%–16%` modeled target | ~45%–50% lower peak OOS |
| **Demo-to-Sale Recovery** | `29.95%` in `3+ OOS` category weeks | `39.85%–43.97%` target band | +4 to +10 pp modeled lift |
| **Aging & RMA Escalation** | Quarterly warehouse review | Weekly automated alert & QA note | 60+ days faster visibility |

---

## 8. Closing Note on Repository History

PR #1 (`product-backbone-v0.1`) is closed without merging as superseded by the shipped `RupeeRisk Ops` repository. Both untouched Phase 1 source files (`AWS_Clean_Upload.csv` and `RESEARCH PAPER-Retail_Pulse.pdf`) remain preserved in `retail-pulse-ai`.
