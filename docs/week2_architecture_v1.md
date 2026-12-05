# System Architecture v1.0 & Decisions Record — PalmPOPT
Version: 1.1 (Non-IoT & Refined Scope)

---

## 1. Architectural Overview & Simplest Baseline

- **Baseline Architecture (Simple):** `User Query -> Model API -> Response`
  - *Limitation:* The baseline model lacks access to Open-Meteo weather and soil moisture feeds, MPOB report benchmarks, action trigger rules, time-lagged feature engineering, CPO/PKO extraction allocation logic, or SciPy techno-economic optimization. It cannot meet NFR2 (yield accuracy), NFR3 (pipeline robustness), or RAI4 (financial and parameter transparency).
- **Requirements-Driven V1 Architecture:** To satisfy requirements FR1-FR5, NFR1-NFR4, and RAI1-RAI4, PalmPOPT incorporates dedicated modules for Open-Meteo weather/soil moisture and MPOB data ingestion/preprocessing (`[O1]`), ensemble ML yield forecasting and CPO/PKO extraction allocation (`[O2]`), SciPy techno-economic optimization (`[O3]`), scope/anomaly guardrails, FastAPI backend, and an interactive dashboard UI.

---

## 2. Component Architecture Breakdown
```text
+-----------------------------------------------------------------------------------+
|                        [O3] INTERACTIVE DASHBOARD & FASTAPI                       |
|            [ Streamlit Dashboard UI + FastAPI Backend Service ]                   |
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|                              SCOPE & SAFETY CONTROL                               |
|             [ Validates Input Ranges, IQR Outliers & Out-of-Scope Inputs ]        |
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|                       [O1] DATA INGESTION & PREPROCESSING                       |
|  +------------------------------+  +--------------------+  +--------------------+  |
|  | Open-Meteo Weather & Soil    |  | Trigger Rules &    |  | MPOB PDF Reports   |  |
|  | (Rain, Temp, Condition, Soil)|  | Historical Data    |  | (PaddleOCR &       |  |
|  |                              |  | (Action Windows,   |  |  LayoutLM)         |  |
|  |                              |  |  Yield & Price)    |  |                    |  |
|  +------------------------------+  +--------------------+  +--------------------+  |
|                                         |                                         |
|  * Imputation (Linear / KNN / MissForest) & Rolling/Lagged Indicators             |
|  * Min-Max Normalization, Trigger Logic & Feature Engineering                     |
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|                 [O2] ENSEMBLE ML & EXTRACTION ALLOCATION                        |
|  +------------------------------+  +--------------------------------------------+  |
|  | Ensemble ML Yield Models     |  | CPO/PKO Extraction & Allocation Module     |  |
|  | (XGBoost, Random Forest,     |  | - CPO & PKO Output (OER / KER)             |  |
|  |  Stacking/Voting) -> FFB     |  | - FFB & Product Allocation (High-level     |  |
|  |                              |  |   residual biomass note only)              |  |
|  +------------------------------+  +--------------------------------------------+  |
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|                 [O3] SCIPY TECHNO-ECONOMIC OPTIMIZATION ENGINE                    |
|  [ Maximizes Net Return ($Z$) via SciPy -> Cash Flows, Material OPEX, ROI (%) ]  |
+-----------------------------------------------------------------------------------+
                                         |
                                         v
+-----------------------------------------------------------------------------------+
|                         EVALUATION & MONITORING POINT                             |
|              [ Tracks Latency (p90), RMSE, MAE, R^2 & Anomaly Alerts ]            |
+-----------------------------------------------------------------------------------+

---

## 3. Architecture Needs Mapping

| Requirement ID | System Need | Architecture Component Response |
| :--- | :--- | :--- |
| **FR1 / NFR3** | Open-Meteo weather/soil moisture & MPOB ingestion with resilience against missing data. | Open-Meteo Client + MPOB Parser + Imputation/Interpolation Engine |
| **FR2 / FR3 / NFR2** | Weather/soil moisture action triggers, feature engineering & non-linear FFB yield prediction. | Trigger & Feature Engineering Pipeline + Ensemble ML Regressor Engine (`XGBoost`, `RF`, `Stacking/Voting`) |
| **FR4 / FR5 / RAI4** | CPO/PKO extraction allocation & SciPy techno-economic cash flow/ROI calculation. | Extraction & Allocation Module + SciPy Techno-Economic & Valuation Engine |
| **NFR1** | Low interaction latency for dashboard rendering. | Streamlit UI + FastAPI Backend with optimized Python pipeline |
| **RAI1 / RAI2** | Extreme weather/trigger anomaly capping & out-of-scope query refusal. | Scope & Safety Control Layer (IQR Outlier Capper & Input Validator) |
| **NFR4** | Instant update of trigger thresholds, OER/KER ratios & unit price constants. | Decoupled YAML/JSON Configuration File Loader |
...
```
---

## 4. Architecture Decision Record (ADR)

| Decision ID | Requirement / Constraint | Alternatives Considered | Selected Option | Trade-off Accepted |
| :--- | :--- | :--- | :--- | :--- |
| **ADR-01** | **NFR2 / FR3:** Upstream FFB yield prediction requires modeling non-linear weather, soil moisture, and temporal interactions. | 1. Pure LLM Prompting<br>2. Linear Regression<br>3. Supervised & Ensemble Tree Models (`XGBoost`, `RF`, `Stacking/Voting`) | **Ensemble Tree Models (`XGBoost`, `RF`, `Stacking/Voting`)** | Requires offline retraining when new yield data arrives, but improves predictive accuracy (`RMSE`, `MAE`, $R^2 \ge 0.80$) and deterministic outputs. |
| **ADR-02** | **FR1 / NFR3:** Open-Meteo API feeds and historical records experience sporadic missing values or gaps. | 1. Drop missing rows<br>2. Zero-filling<br>3. Linear Interpolation / Imputation + Rolling/Lagged Indicators | **Linear Interpolation / Imputation + Rolling/Lagged Indicators** | Adds slight preprocessing overhead, but prevents pipeline crashes and preserves temporal continuity. |
| **ADR-03** | **FR4 / FR5 / RAI4:** CPO/PKO extraction allocation and techno-economic optimization must remain verifiable and free of LLM hallucinations. | 1. End-to-end LLM financial generation<br>2. Deterministic Extraction & Allocation + SciPy Techno-Economic Engine | **Deterministic Extraction & Allocation + SciPy Techno-Economic Engine** | Requires explicit formula and parameter setup, but provides verifiable allocations, cash flows, `OPEX`, `ROI (%)`, and net return (`RM`). |

---

## 5. Requirements Traceability Matrix

| Objective | Requirement ID | Evaluation Criterion | Architecture Element | Later Evidence / Testing Method |
| :--- | :--- | :--- | :--- | :--- |
| **O1** | **FR1 / NFR3** | Data Pipeline Robustness | Open-Meteo & MPOB Ingestion + Imputation/Normalization & Trigger Preprocessor | Automated pipeline script execution with missing synthetic weather/report data (`test_pipeline.py`). |
| **O2** | **FR3 / NFR2 / RAI1** | FFB Yield Accuracy, Allocation & Anomaly Capping | Ensemble ML Regressor + CPO/PKO Extraction & Allocation Module + IQR Anomaly Guardrail | Evaluation script calculating `RMSE`, `MAE`, $R^2$ Score, and outlier capping rate on test split (`eval_model.py`). |
| **O3** | **FR4 / FR5 / RAI4** | SciPy Techno-Economic Optimization & Transparency | SciPy Optimization & Valuation Engine + FastAPI Backend | Unit/integration tests comparing cash flows, `OPEX`, `ROI (%)`, and net `RM` against reference benchmarks (`test_economics.py`). |
| **O3** | **NFR1** | System Response Latency | Streamlit User Interface + FastAPI Backend + Feature Pipeline | End-to-end latency logging during 100 interactive session simulations (`benchmark_latency.py`). |
