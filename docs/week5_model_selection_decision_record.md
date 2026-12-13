# Model Selection Decision Record (MSDR) — PalmPOPT
**Version:** 1.0  
**Date:** 2026-12-13  
**Owner:** Muhammad Isbullah bin Md Hambali  
**Workspace / Repository Root:** `https://github.com/muhammadisbullah/ai-engineering-palm-oil-opt/`  
**Decision Status:** Selected (`Candidate_B_RandomForest` as primary model for `soil_moisture` forecasting on `prepared_timeseries.csv`, with `Candidate_A` as fast-latency alternative)

---

## 1. Decision Context and Traceability

- **Project & Intended Users:** **PalmPOPT** decision-support pipeline for plantation monitoring, trigger evaluation, and techno-economic analysis (non-IoT scope; excludes physical IoT hardware, agronomic management logs such as soil type/drainage/chemical logs, and detailed biomass waste mass balances).
- **Task & Evaluation Target:** Supervised tabular regression on `['temperature', 'precipitation']` predicting `soil_moisture` across a chronological split (`355` training rows, `10` held-out evaluation items in `evaluation/week5_private_eval.json`). Note: `data/processed/prepared_timeseries.csv` contains columns `['timestamp', 'temperature', 'precipitation', 'soil_moisture']`; downstream FFB yield forecasting (`ffb_yield_tons_ha`), `CPO/PKO` allocation, and `SciPy` techno-economic optimization remain tied to the full integrated schema and future evaluation stages.
- **Topic 2 Traceability:** `FR1`, `FR2`, `FR3`, `FR4`, `FR5`, `NFR1`, `NFR2`, `NFR3`, `RAI1`, `RAI3`, `RAI4`, and `ADR-01`–`ADR-03`.
- **Topic 3 Prepared Artefact & Manifest:** `data/processed/prepared_timeseries.csv` and `data/week3_manifest.json`.
- **Topic 4 Quality Gate & Permitted Scope:** Gate status per `docs/week4_data_quality_report.md` (`GO WITH CONDITIONS` / verified local non-IoT dataset with zero PII).

---

## 2. Build / Buy / Adopt / Adapt Position

- **Build (Task-Specific Tabular Regression — Selected):** Fit supervised tabular regressors directly on the `355`-row chronological training split from `data/processed/prepared_timeseries.csv`. Provides deterministic numerical predictions, local execution (`RM 0.00` API cost), and direct compatibility with downstream triggers and numerical solvers.
- **Buy / Consume (Hosted LLM API — Excluded):** Avoids numerical hallucination, external data transfer, and per-token billing on structured tabular regression.
- **Adopt (Pretrained Foundation Time-Series Model — Deferred):** Heavy runtime/memory overhead compared to lightweight tabular regressors on structured weather/moisture features.
- **Adapt (Fine-Tuning / PEFT / LoRA — Not Applicable at This Stage):** Tabular tree/linear regressors do not use neural LLM adapter fine-tuning; deferred unless a persistent model capability gap is demonstrated.

---

## 3. Candidate Evidence

| Candidate | Model ID & Version | Access Path & Runtime | Licence | Source & Date Checked | Test Status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Candidate A** | `XGBRegressor` / `GradientBoostingRegressor` (per `evaluation/week5_run_config.json`) | Local Python execution (`notebook/week5_model_selection.ipynb`) | Open-source (`Apache-2.0` / `BSD-3-Clause`) | Official XGBoost / scikit-learn docs (Checked: 2026-12-13) | Tested (`10/10` scored, `0` errors) |
| **Candidate B** | `sklearn.ensemble.RandomForestRegressor` (version per `evaluation/week5_run_config.json`) | Local Python execution (`notebook/week5_model_selection.ipynb`) | BSD-3-Clause | https://scikit-learn.org/stable/ (Checked: 2026-12-13) | Tested (`10/10` scored, `0` errors) |
| **Candidate C** | `sklearn.linear_model.Ridge` (version per `evaluation/week5_run_config.json`) | Local Python execution (`notebook/week5_model_selection.ipynb`) | BSD-3-Clause | https://scikit-learn.org/stable/ (Checked: 2026-12-13) | Tested (`10/10` scored, `0` errors) |

---

## 4. Seven-Axis Comparison

| Axis | Candidate A | Candidate B (`RandomForestRegressor`) | Candidate C (`Ridge`) |
| :--- | :--- | :--- | :--- |
| **Privacy / Data Handling** | Observed: 100% local execution; no external API calls (`RAI3`). | Observed: 100% local execution; no external API calls (`RAI3`). | Observed: 100% local execution; no external API calls (`RAI3`). |
| **Lineage / Licence** | Observed: Open-source licence; inspectable feature importance. | Observed: BSD-3-Clause; inspectable tree ensemble feature importance. | Observed: BSD-3-Clause; explicit linear coefficients. |
| **Performance Evidence** | Observed: `MAE = 0.025851`, `RMSE = 0.026899` (`10/10` items). | Observed: `MAE = 0.024986`, `RMSE = 0.026649` (`10/10` items). | Observed: `MAE = 0.032463`, `RMSE = 0.037835` (`10/10` items). |
| **Functionality** | Observed: Multivariate numeric regression (`temperature`, `precipitation` -> `soil_moisture`). | Observed: Multivariate numeric regression (`temperature`, `precipitation` -> `soil_moisture`). | Observed: Multivariate numeric regression (`temperature`, `precipitation` -> `soil_moisture`). |
| **Control / Deployment** | Observed: Deterministic seed (`42`), full hyperparameter control. | Observed: Deterministic seed (`42`), full tree/depth control. | Observed: Deterministic `alpha=1.0`, simple linear baseline. |
| **Cost / TCO** | Observed: `RM 0.00` (Local self-hosted CPU; token cost N/A). | Observed: `RM 0.00` (Local self-hosted CPU; token cost N/A). | Observed: `RM 0.00` (Local self-hosted CPU; token cost N/A). |
| **Engineering Effort** | Observed: Low; integrates directly into Python pipeline. | Observed: Low; standard `scikit-learn` dependency. | Observed: Very low; minimal computational footprint. |

---

## 5. Hard-Filter Results

- **Hard Constraints (`H1`–`H4`):** Local privacy/no-PII compliance (`H1`), multivariate feature support (`H2`), open-source/zero-paid-API eligibility (`H3`), and successful execution with low latency (`H4`) — all `PASS` for Candidates A, B, and C.
- **Soft Priorities (`S1`–`S2`):** Lower prediction error (`MAE`/`RMSE`) and lower inference latency (`median_latency_seconds`).

---

## 6. Private Mini Evaluation

- **Benchmark:** `evaluation/week5_private_eval.json` (`10` items across `extreme_or_boundary`, `normal_season`, and `trigger_regime` on chronological held-out rows from `data/processed/prepared_timeseries.csv`).

| Candidate | Attempted / Completed / Scored / Errors | `MAE` | `RMSE` | Median Latency (s) | Cost |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Candidate A** | `10 / 10 / 10 / 0` | `0.025851` | `0.026899` | `0.000854` | `RM 0.00 (Local self-hosted CPU; token cost N/A)` |
| **Candidate B (`RandomForestRegressor`)** | `10 / 10 / 10 / 0` | `0.024986` | `0.026649` | `0.004733` | `RM 0.00 (Local self-hosted CPU; token cost N/A)` |
| **Candidate C (`Ridge`)** | `10 / 10 / 10 / 0` | `0.032463` | `0.037835` | `0.000824` | `RM 0.00 (Local self-hosted CPU; token cost N/A)` |

- **Limitations & Failure Diagnosis:** Zero execution errors occurred (`0/30` runs). A 10-item held-out evaluation is selection evidence rather than proof of full generalization; `Candidate_C_RidgeBaseline` shows higher error than both non-linear tree candidates, indicating non-linear relationships in weather-to-moisture dynamics.

---

## 7. Selected Model and Trade-Offs

- **Selected Model:** **`Candidate_B_RandomForest`** (`RandomForestRegressor`) is selected for lowest `MAE` (`0.024986`) and `RMSE` (`0.026649`), while keeping sub-5 ms (`0.004733 s`) local CPU inference latency and `RM 0.00` cost. `Candidate A` remains a strong lower-latency alternative (`0.000854 s`) with nearly identical accuracy.

---

## 8. Adaptation / Intervention Decision

- **Decision:** Retain task-specific tabular regression without LLM fine-tuning/PEFT/RAG. Next interventions: add input validation and outlier/anomaly guardrails (`Topic 6`) and evaluate full integrated yield/allocation/optimization performance (`Topic 8`).

---

## 9. Revisit / Swap Triggers

- Revisit if full evaluation misses `NFR2` targets (`R² ≥ 0.80`, `RMSE < 0.15`), if end-to-end latency breaches `NFR1` (`< 3,000 ms`), or if Topic 3/4 data artefacts and schema change.

---

## 10. Decision Version

- **Version:** `1.0` | **Date:** `2026-12-13` | **Owner:** `Muhammad Isbullah bin Md Hambali` | **Evidence:** `evaluation/week5_private_eval.json`, `evaluation/week5_evaluation_results.csv`, `evaluation/week5_summary.json`, `evaluation/week5_run_config.json`, `notebook/week5_model_selection.ipynb`.