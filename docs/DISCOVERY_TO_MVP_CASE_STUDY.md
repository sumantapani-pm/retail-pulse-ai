# Discovery to MVP Case Study: RetailPulse AI -> RupeeRisk Ops

**Author:** Sumanta Pani · **Live Playground:** [RetailPulse AI Simulator](https://sumantapani-pm.github.io/retail-pulse-ai/) · **Live WBR:** [RupeeRisk Ops Dashboard](https://sumantapani-pm.github.io/distributor-ops-command-center/)  
**Repos:** [retail-pulse-ai](https://github.com/sumantapani-pm/retail-pulse-ai) (Phase 1) · [distributor-ops-command-center](https://github.com/sumantapani-pm/distributor-ops-command-center) (Phase 2)

---

## Context & My Role

I have spent 11+ years working in Indian retail, telecom, and distributor operations, running territories, distributor networks, and store teams. My strength sits on the business and operations side: framing the right problem, defining practical metrics, checking business logic, and designing weekly review workflows that teams actually use. I led those areas across this project family, with AI-assisted coding used to build the scripts and web pages. All numbers come from synthetic data (`Helio Retail Systems`), with zero employer or customer records used.

---

## 1. The Operational Problem

Indian multi-tier distribution networks rarely lose revenue all at once. Margin and share erode quietly through four weekly blind spots:
1. **Unmonitored stockouts** on fast-moving SKUs, especially during festive peaks.
2. **Delayed replenishment** from late purchase orders and uncalibrated safety-stock freezes.
3. **Aging overhang and transit damage** tying up distributor working capital and driving avoidable RMAs.
4. **Silent churn and wasted promoter effort** when field demos happen against empty shelves.

---

## 2. Phase 1 Discovery (`RetailPulse AI`)

Phase 1 tested whether a lightweight, flat retailer summary could flag churn early using `RESEARCH PAPER-Retail_Pulse.pdf` and `AWS_Clean_Upload.csv` (`1,000` synthetic retailer rows, zero missing values):

- **Baseline mix:** `520` churned (`52.0%`) vs. `480` retained (`48.0%`).
- **Days since last order:** Avg `90.3` days overall (`133.4` churned vs. `43.6` retained; range `0`-`179`, median `93.0`).
- **Order value & frequency:** Avg `1,036.31` AOV (`1,041.21` churned vs. `1,030.99` retained) and avg `247.9` total orders (`250.9` churned vs. `244.8` retained).

**Decision gate:** A flat table flags *who* stopped ordering only after recency degrades. It cannot show *why* sales slipped or what a territory lead should approve on Monday morning. Rather than layering more complexity onto a static CSV, Phase 2 rebuilt the problem as a weekly operational warehouse and review workflow.

---

## 3. Phase 2 MVP (`RupeeRisk Ops`)

Using a single verified source of truth (`bi/dashboard_compact.json`, aggregated from a `171,026`-row `Helio Retail Systems` synthetic star schema across `52` ISO weeks, `36` SKUs, `15` distributors, and `120` stores), Phase 2 delivered:

- **Verified FY26 baseline:** `INR 223.85 Cr` net sell-through (`381,118` units), `9.20%` overall stockout rate (`29.04%` Festive W42-W46 vs. `7.08%` non-festive), `94.86%` PO fill rate, `75.56%` OTIF, `2.85%` return rate (`INR 6.30 Cr`), and `INR 12.12 L` in `90+d` aging stock at Week 52.
- **Root-cause insights:** Demo-to-sale conversion drops `14.02 pp` from `0 OOS` (`43.97%`) to `3+ OOS` (`29.95%`). `SH-104 GlideBot Vac S3` drives `140` transit-damaged return units network-wide (`72` at `D05 Kaveri Trade Hub` alone). `PC-108 ScaleIQ Body Analyzer` at `D13 Vindhya Wholesale Grid` recorded `24` stockout days over four weeks despite a `100.0%` PO fill rate due to an early aging hold.
- **Human-in-the-loop governance:** All triage items start in `PENDING_REVIEW` and require explicit reviewer approval before any dispatch or email goes out.
- **Interactive Recovery Simulator (`retail-pulse-ai/index.html`):** Reads directly from `distributor-ops-command-center/bi/dashboard_compact.json` so business stakeholders can test Region, Festive/Period, Stockout Reduction (`0-50%`), and Return Reduction (`0-50%`) scenarios live in the browser.

---

## 4. Before vs. After Impact *(Modeled Benchmarks)*

> All values below are **modeled benchmarks** derived from the synthetic `Helio Retail Systems` dataset and standard weekly review workflows, not historical employer results.

| Operational Dimension | Before (Spreadsheet-Led) | After (WBR + Simulator + Human Review) | Modeled Benchmark |
| :--- | :--- | :--- | :--- |
| **Weekly Triage Prep Time** | ~6-8 hrs manual joins and email drafting | ~35-45 mins structured review and sign-off | ~85% less prep time |
| **Stockout Risk Detection** | 5-7 days after week close | Next-day Monday 09:00 refresh | 4-6 days earlier |
| **Festive Peak Stockout Rate** | `29.04%` (W42-W46 synthetic baseline) | `14%`-`16%` target with pre-peak split POs | 45%-50% lower peak OOS |
| **Demo-to-Sale Conversion** | `29.95%` in `3+ OOS` category weeks | `39.85%`-`43.97%` target band | +4 to +10 pp lift |
| **Aging & RMA Escalation** | Quarterly warehouse review | Weekly SKU-lane exception & QA audit note | 60+ days faster |

---

## 5. Practical Lessons Learned

1. **Frame around revenue and promoter impact, not alert volume:** Ranking `PA-101` and `PC-103` by stockout days and revenue at risk produces a shorter, actionable Monday list than raw threshold alerts.
2. **Keep automation inside review guardrails:** The `D13` aging-freeze case (`24` OOS days despite `100.0%` fill rate) shows why blanket rules need a human check before pausing replenishment.
3. **One source of truth prevents metric drift:** Serving the Phase 1 simulator directly from `distributor-ops-command-center/bi/dashboard_compact.json` ensures every KPI matches the live WBR dashboard.
