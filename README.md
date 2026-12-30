# RetailPulse AI

B2B Retailer Churn Discovery, Research Spec & Risk Scoring Prototype

**[Live Churn Predictor](https://sumantapani-pm.github.io/retail-pulse-ai/churn.html)** | **[Live Recovery Simulator](https://sumantapani-pm.github.io/retail-pulse-ai/)** | **[Discovery Case Study](docs/DISCOVERY_TO_MVP_CASE_STUDY.md)** | **[RupeeRisk Ops WBR](https://sumantapani-pm.github.io/distributor-ops-command-center/)**

Phase 2 Operational Warehouse: [RupeeRisk Ops (`distributor-ops-command-center`)](https://github.com/sumantapani-pm/distributor-ops-command-center) · Portfolio Hub: [sumantapani-pm.github.io](https://sumantapani-pm.github.io/)

*Disclosure: Built on a 100% synthetic B2B retailer sample (`AWS_Clean_Upload.csv`, zero proprietary records); Sumanta Pani owns problem framing, metric definitions, business-logic checks, and operational recommendations, with AI-assisted coding used during build.*

Flat retailer churn trackers tell territory leads who stopped ordering only after recency degrades, so RetailPulse AI documents the Phase 1 B2B distributor churn discovery research and pairs `AWS_Clean_Upload.csv` (`1,000` synthetic rows) with a transparent, pure-Python L2 Logistic Regression predictor (`churn.html`). Across the sample, `52.0%` of retailers (`520` of `1,000`) are labeled churned, averaging `90.3` days since last order (`133.4` days churned vs. `43.6` days retained) and `1,036.31` AOV.

**Tech Stack:** Python (stdlib) · L2 Logistic Regression · Standalone HTML/JS · Inline SVG · GitHub Pages

---

## Context & My Role

I have spent 11+ years working in Indian retail, telecom, and distributor operations, running territories, distributor networks, and store teams. My strength sits on the business and operations side: framing the right problem, defining practical metrics, checking business logic, and designing weekly review workflows that teams actually use. I led those areas across this project family, with AI-assisted coding used to build the scripts and web pages. All numbers come from synthetic data (`Helio Retail Systems`), with zero employer or customer records used.

---

## Baseline Churn Sample Metrics (1,000-Row Synthetic Dataset)

All figures below come directly from the preserved [`AWS_Clean_Upload.csv`](AWS_Clean_Upload.csv) sample (`RET_0001` to `RET_1000`, `5` columns, zero missing values) and the fitted model export [`data/churn_model_params.json`](data/churn_model_params.json) (rebuilt deterministically via `python3 scripts/train_churn_model.py`, `80/20` stratified split, `seed=42`).

| Metric | Overall (`n = 1,000`) | Retained (`Churned_YesNo = 0`) | Churned (`Churned_YesNo = 1`) |
| :--- | ---: | ---: | ---: |
| **Row Count / Share** | **`1,000` (`100.0%`)** | `480` (`48.0%`) | `520` (`52.0%`) |
| **Avg `DaysSinceLastOrder`** | **`90.3` days** (range `0`-`179`, median `93.0`) | `43.6` days (range `0`-`90`) | `133.4` days (range `91`-`179`) |
| **Avg `AvgOrderValue`** | **`1,036.31`** (range `50.46`-`1,998.74`, median `1,066.95`) | `1,030.99` | `1,041.21` |
| **Avg `TotalOrders`** | **`247.9`** (range `1`-`499`, median `242.5`) | `244.8` | `250.9` |

**Held-Out Test Metrics (`n = 200`, L2 Logistic Regression, `l2_lambda = 1.0`, threshold `0.50`):**

| Evaluation Metric | Held-Out Test (`n = 200`) | Train Split (`n = 800`) | Context |
| :--- | ---: | ---: | :--- |
| **Accuracy** | **`1.0000`** | `0.9938` | `TN=96, FP=0, FN=0, TP=104` (test) |
| **Precision** | **`1.0000`** | `0.9881` | Zero false positives on held-out split |
| **Recall** | **`1.0000`** | `1.0000` | Zero missed churned rows on held-out split |
| **F1 Score** | **`1.0000`** | `0.9940` | Balanced across `104` pos / `96` neg |
| **ROC-AUC** | **`1.0000`** | `1.0000` | Exact Mann-Whitney rank-sum AUC |

<p><img src="https://raw.githubusercontent.com/sumantapani-pm/retail-pulse-ai/main/churn-predictor.jpg" alt="RetailPulse AI B2B Churn Risk Predictor" width="100%" /></p>

### Key B2B Churn & Retention Takeaways

1. **Recency dominates the Phase 1 sample:** `DaysSinceLastOrder` carries a standardized logistic weight of **`+7.0891`**, while `AvgOrderValue` (`+0.1705`) and `TotalOrders` (`-0.0497`) sit near zero. Churned accounts average `133.4` idle days compared with `43.6` days for retained accounts.
2. **Transparent synthetic separability check:** In `AWS_Clean_Upload.csv`, `Churned_YesNo` splits cleanly at `DaysSinceLastOrder > 90` (retained `0`-`90`, churned `91`-`179`). That deterministic rule explains the `1.0000` held-out test metrics; real distributor churn is substantially noisier and requires operational signals beyond invoice recency.
3. **Why risk tiers still need plain-English triage:** [`churn.html`](churn.html) maps probabilities into actionable review queues (`Low <35%`, `Medium 35-65%`, `High >65%`) with suggested sales and operations checks before sending outreach.
4. **Why Phase 2 (`RupeeRisk Ops`) went deeper:** Because flat recency cannot reveal *why* an account stopped reordering, Phase 2 ([`distributor-ops-command-center`](https://github.com/sumantapani-pm/distributor-ops-command-center)) tracks weekly stockouts, late POs, aging freezes, promoter conversion (`14.02 pp` drop at `3+` OOS SKUs), and transit returns across a `171,026`-row star schema.

<p><img src="https://raw.githubusercontent.com/sumantapani-pm/retail-pulse-ai/main/simulator.jpg" alt="RetailPulse AI Recovery Simulator" width="100%" /></p>

---

## Architecture

```text
AWS_Clean_Upload.csv (1,000 rows, 5 cols, preserved Phase 1 sample)
        |
        v
scripts/train_churn_model.py (pure Python stdlib, 80/20 stratified split, seed=42)
  Fits train-only scaler + L2 Logistic Regression (Newton-Raphson, lambda=1.0)
  Computes held-out Accuracy, Precision, Recall, F1, ROC-AUC & Confusion Matrix
        |
        v
data/churn_model_params.json (weights, scaler, metrics, presets, parity rows)
        |
        v
churn.html (standalone light-theme B2B Churn Risk Predictor, zero CDN, zero backend)
  Sliders & 3 CSV presets · Risk Tier (<35% / 35-65% / >65%) · Copy Risk Note


Separate Sibling Repository (Phase 2 Warehouse)
  distributor-ops-command-center (171,026 rows, Helio Retail Systems synthetic data)
    -> bi/dashboard_compact.json (CORS-enabled JSON fetched directly by index.html)
```

---

## Repository Structure

```text
retail-pulse-ai/
├── README.md                            # Project overview, baseline sample metrics & model scorecard
├── churn.html                           # Standalone B2B Churn Risk Predictor (GitHub Pages)
├── index.html                           # Interactive Ops & Recovery Simulator (reads RupeeRisk Ops JSON)
├── AWS_Clean_Upload.csv                 # Preserved Phase 1 synthetic sample (1,000 rows, untouched)
├── RESEARCH PAPER-Retail_Pulse.pdf      # Preserved Phase 1 B2B distributor research write-up (untouched)
├── scripts/
│   └── train_churn_model.py             # Pure-Python L2 Logistic Regression trainer
├── data/
│   └── churn_model_params.json          # Fitted scaler, weights, held-out metrics, presets & parity rows
└── docs/
    └── DISCOVERY_TO_MVP_CASE_STUDY.md   # 1-page Phase 1-to-Phase 2 case study (modeled benchmarks labeled)
```

---

## Reproduce Locally (Zero External Python Dependencies)

Retrain the logistic model from `AWS_Clean_Upload.csv`, verify JavaScript parity against Python `predict_proba`, and check inline scripts:

```bash
# 1. Retrain L2 Logistic Regression and regenerate data/churn_model_params.json
python3 scripts/train_churn_model.py

# 2. Preview both churn.html and index.html locally
python3 -m http.server 8000
# Open http://localhost:8000/churn.html or http://localhost:8000/

# 3. Verify inline JS syntax (requires Node.js)
python3 -c "import re, pathlib; s=re.search(r'<script>(.*)</script>', pathlib.Path('churn.html').read_text(), re.S).group(1); pathlib.Path('/tmp/churn_check.js').write_text(s)" && node --check /tmp/churn_check.js && rm -f /tmp/churn_check.js
```

---

## Methodology, Ownership & Relationship to RupeeRisk Ops

- **Two Distinct Scopes (Do Not Mix Figures):** **RetailPulse AI** (`this repo`) covers Phase 1 churn discovery (`AWS_Clean_Upload.csv`, `1,000` rows, `RESEARCH PAPER-Retail_Pulse.pdf`) and the standalone B2B Churn Risk Predictor (`churn.html`). **RupeeRisk Ops** ([`distributor-ops-command-center`](https://github.com/sumantapani-pm/distributor-ops-command-center)) is the separate Phase 2 distributor inventory and WBR engine (`171,026` rows, `INR 223.85 Cr`, `Helio Retail Systems` synthetic data), which also feeds [`index.html`](index.html) directly at runtime.
- **PR #1 History:** Pull request #1 (`Commit 001: Product Backbone v0.1`, branch `product-backbone-v0.1`) is preserved closed as superseded by the shipped RupeeRisk Ops MVP and this updated discovery and scoring suite.
- **Synthetic Data & AI-Assisted Build Disclosure:** All retailer rows, metrics, and scenarios are synthetic (`Helio Retail Systems` and `AWS_Clean_Upload.csv`), with zero employer or customer records used. Problem framing, metric definitions, business-logic checks, and operational recommendations are owned by **Sumanta Pani**, with AI-assisted coding used to build the scripts and web pages. **Sumanta Pani** · [LinkedIn](https://www.linkedin.com/in/sumantapani-pm) · [sumantapn89@gmail.com](mailto:sumantapn89@gmail.com)
