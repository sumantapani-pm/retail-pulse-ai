# RetailPulse AI: Problem Discovery & Product Spec

*Phase 1 discovery and B2B distributor churn research that directly led to the working prototype **[RupeeRisk Ops](https://github.com/sumantapani-pm/distributor-ops-command-center)** ([Live WBR Dashboard](https://sumantapani-pm.github.io/distributor-ops-command-center/)).*

## Context & My Role
I am a **Business Operations & Commercial Leader (11+ years)**, not a software engineer. This repository documents the **discovery, problem framing, and product hypothesis** from my retail and distributor operations experience in India (channel partners managing 20 to 500 retail accounts).

## What This Repo Contains
- **`RESEARCH PAPER-Retail_Pulse...`**: Research write-up on B2B distributor pain points, revenue leakage, outstanding recovery, and retention risk.
- **`AWS_Clean_Upload.csv`**: Cleaned sample dataset prepared for no-code churn exploration.

## Problem Statement
Indian B2B distributors rarely lose revenue overnight. It erodes through four blind spots:
1. **Revenue leakage** from delayed replenishment and unmonitored stockouts
2. **Outstanding recovery delays** across credit-heavy retail accounts
3. **Inventory risk** (slow-moving aging stock and transit damage)
4. **Silent churn** when high-value accounts drop order frequency

## Product Hypothesis (Non-ERP Layer)
Rather than replacing a distributor's accounting system (such as TallyPrime or SAP Business One), a lightweight operational intelligence layer should convert exported logs into clear weekly triage decisions, with a human manager approving every action.

*Note: This repository is the **concept and research spec** (not a live ERP connector).*

## Phase 2: Working Prototype (MVP Shipped)
The empty MVP placeholder from this initial spec has been built and shipped as a separate working repository using synthetic data:
- **Repository:** [RupeeRisk Ops: Distributor Triage & Revenue-at-Risk Engine](https://github.com/sumantapani-pm/distributor-ops-command-center)
- **Live WBR Dashboard:** [sumantapani-pm.github.io/distributor-ops-command-center](https://sumantapani-pm.github.io/distributor-ops-command-center/)
- **What changed in Phase 2:** 171,026-row synthetic star schema (52 ISO weeks, 36 SKUs, 15 distributors, 120 stores), SQL KPI views, promoter conversion vs. stockout analysis, aging/returns diagnostics, and a human-in-the-loop (HITL) approval queue.

## Author
**Sumanta Pani** · [LinkedIn](https://www.linkedin.com/in/sumantapani-pm) · sumantapn89@gmail.com
