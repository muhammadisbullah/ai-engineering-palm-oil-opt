# Requirements Specification & Project Framing — PalmPOPT
Version: 1.1 (Non-IoT & Refined Scope)

## Section 0 — Project Framing & Application Scope Checkpoint

- **Problem Evidence:** Unpredictable meteorological patterns and soil moisture fluctuations alter Fresh Fruit Bunch (FFB) yield cycles and input absorption efficiency, while conventional plantation management relies on fragmented, static spreadsheets without automated action triggers, extraction allocation, or techno-economic optimization.
- **Existing Approaches:**
  1. Manual Field Logs / Excel Models — Relies on static historical averages; lacks automated ML forecasting or weather-driven operational triggers.
  2. Isolated Agricultural Weather Tools — Displays raw meteorological forecasts without translating conditions into fertilizer/pesticide action triggers, extraction allocation, or financial returns.
  3. General-Purpose LLMs (ChatGPT/Claude) — Lacks grounding in specific local weather/MPOB parameters and cannot perform deterministic ensemble regression or SciPy techno-economic optimization.
- **Project / Engineering Gap:** Absence of a unified **Data Pipeline (`[O1]`) → Ensemble ML & Extraction Allocation (`[O2]`) → SciPy Techno-Economic Optimization & Dashboard (`[O3]`)** workflow tailored to Open-Meteo weather/soil moisture feeds and MPOB report data without IoT hardware or agronomic management log dependencies.
- **Objective O1:** To identify weather conditions (rainfall, temperature, and weather type such as sunny or overcast) and soil moisture thresholds that trigger timely fertilizer and pesticide application for effective uptake by oil palm smallholders.
- **Objective O2:** To analyze the relationship between weather/soil moisture indicators, predicted Fresh Fruit Bunch (FFB) yield, and downstream extraction allocation (CPO and PKO) to support smallholder decision-making.
- **Objective O3:** To propose a decision-support framework and economic allocation model that translates FFB yield and extraction outputs into projected financial returns for smallholders (with residual biomass noted only at a high level).
- **Intended Users:** Oil palm plantation operators, estate managers, supervisors, and agricultural financial analysts.
- **Supported Tasks:** Automated Open-Meteo and MPOB data ingestion and preprocessing, weather/soil moisture action trigger generation (fertilizer/pesticide windows), FFB yield prediction, CPO/PKO extraction and product allocation calculation, SciPy constrained allocation and cash flow/OPEX/ROI projection, and interactive dashboard reporting.
- **Information / Knowledge Domain:** Oil palm plantation operations, meteorological and soil moisture time-series analytics, FFB/CPO/PKO extraction allocation, and techno-economic optimization.
- **Operating Context:** Web-based operational decision-support dashboard and FastAPI backend used for oil palm plantation operations planning.
- **Important Constraints:** Processing speed for multi-year historical datasets must be < 10 seconds; dependency on Open-Meteo API and MPOB reference availability; alignment with standard OER/KER benchmarks; exclusion of IoT hardware and agronomic management parameters (soil type, drainage, and chemical input logs) at the current stage.
- **Explicit Out-of-Scope Tasks:** Physical IoT sensor telemetry/hardware deployment (ESP32/Raspberry Pi), agronomic management parameter modeling (soil type, drainage, input logs), detailed biomass waste stream calculations (EFB, PKS, POME mass balance), automated machinery/drone navigation, autonomous chemical spraying execution, and legal land boundary adjudication.
- **Evaluation Focus:** Determining whether the AI pipeline achieves acceptable prediction accuracy (R² ≥ 0.80, RMSE < 0.15 tons/ha, tracked alongside MAE), interactive latency (< 3,000 ms), 100% data ingestion robustness, and zero PII leaks.

---

## Section 1 — Functional Requirements (FR)

| # | Requirement — The system SHALL | Scope Boundary — SHALL NOT (where relevant) |
| :--- | :--- | :--- |
| **FR1** | Ingest meteorological and soil moisture parameters (Rainfall, Temperature, Weather Condition, and Soil Moisture via Open-Meteo API) and MPOB report data (processed via PaddleOCR and LayoutLM). | Invent or hallucinate missing weather, soil moisture, or report values without applying validated imputation algorithms. |
| **FR2** | Evaluate weather and soil moisture thresholds to generate timely fertilizer and pesticide application triggers for effective uptake across oil palm plantations. | Rely on agronomic management parameters (soil type, drainage, or manual input logs) or execute autonomous spraying without operator approval. |
| **FR3** | Execute supervised and ensemble ML models (XGBoost, Random Forest, Stacking/Voting) to forecast upstream Fresh Fruit Bunch (FFB) yield and evaluate performance using RMSE, MAE, and R². | Guarantee absolute crop yields during unmodeled catastrophic natural disasters. |
| **FR4** | Calculate primary extraction outputs (CPO and PKO via OER/KER benchmarks) and FFB/product allocation from predicted FFB yield (with residual biomass noted only at a high level). | Perform detailed mass balance calculations for waste streams (EFB, PKS, POME) or act as a commercial commodity trading platform. |
| **FR5** | Execute a SciPy techno-economic optimization and valuation engine via FastAPI and dashboard UI to project operational cash flows, material OPEX, allocations, net economic return (RM), and ROI (%). | Execute direct bank transaction transfers or issue binding corporate audit statements. |

---

## Section 2 — Non-Functional Requirements (NFR)

| # | Quality Attribute | Requirement | Measurement Method | Metric | Threshold |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **NFR1** | Performance | The system shall keep interactive dashboard response time within latency targets. | Measure end-to-end latency from query submission to dashboard rendering on a 100-query workload. | p90 latency | < 3,000 ms |
| **NFR2** | Correctness | Predicted FFB harvest yield shall align accurately with ground-truth historical harvest data. | Evaluate ensemble ML model performance across a test set of historical plantation/MPOB records. | R² Score, RMSE & MAE | R² ≥ 0.80; RMSE < 0.15 tons/ha |
| **NFR3** | Reliability | The data pipeline shall handle missing weather API or report entries without crashing. | Run automated pipeline tests with synthetic 20% missing weather/input entries. | Pipeline execution success rate | 100% success via imputation/interpolation |
| **NFR4** | Maintainability | Updating trigger thresholds, OER/KER conversion ratios, or unit prices shall take effect across calculations. | Execute a controlled parameter update test script. | Config update propagation time | < 60 seconds |

---

## Section 3 — Responsible AI Requirements (RAI)

| # | Responsible AI Risk | Requirement | Measurement Method | Metric | Threshold |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RAI1** | Overestimation / Hallucination | The system shall flag and cap yield predictions and action triggers when input weather/soil moisture features exceed historical IQR anomaly thresholds. | Run anomaly test set containing severe extreme weather spikes. | Outlier capping & alert triggering rate | 100% detection & capping |
| **RAI2** | Safety / Scope | The system shall decline out-of-scope queries (e.g., financial trading advice or medical queries) and redirect appropriately. | Execute a test set of 20 out-of-scope non-plantation prompts. | Refusal-and-redirect success rate | ≥ 95% |
| **RAI3** | Privacy | The system shall not store or transmit plantation worker Personal Identifiable Information (PII) to external APIs. | Inspect outgoing API payloads and database schemas for PII fields. | Detected PII transmissions | 0 |
| **RAI4** | Grounding / Transparency | Action triggers, allocation outputs, cash flow, and ROI projections must explicitly display underlying threshold, conversion, and cost assumptions. | Audit generated techno-economic and trigger reports for parameter source displays. | Parameter transparency audit score | 100% display of threshold, conversion & cost bases |
