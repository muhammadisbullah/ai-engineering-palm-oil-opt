# PalmPOPT — AI-Driven Forecasting for Oil Palm Yield
> An integrated AI Engineering solution that synthesizes meteorological forecasting and field-level agronomic parameters to predict upstream palm oil yields, project downstream biomass valorization output, and dynamically model operational cash flow.

---

## Problem Statement

Oil palm smallholders and plantation operators face significant productivity and financial volatility due to
unpredictable rainfall fluctuations, ambient temperature stress, and suboptimal soil moisture conditions
(Delgado et al., 2024). In oil palm cultivation, maintaining adequate soil water availability is critical not only
for Fresh Fruit Bunch (FFB) development and oil extraction potential, but also for ensuring effective
nutrient uptake from fertilizers and field chemical applications (Delgado et al., 2024; Sham et al., 2024).
When fertilizers or agrochemicals are applied during excessively dry periods or ahead of heavy rainfall, nutrient absorption is impaired and substantial input losses occur through surface run-off and deep
percolation, directly reducing fertilizer use efficiency and increasing operational costs (Sham et al., 2024).

Despite these agroclimatic dependencies, smallholders largely rely on static, calendar-based schedules rather
than real-time meteorological triggers to guide field interventions and resource allocation (Kamil et al.,
2026). Furthermore, existing workflows rarely link agroclimatic FFB yield forecasts with downstream
extraction calculations specifically Crude Palm Oil (CPO) and Palm Kernel Oil (PKO) recovery, alongside
brief consideration of residual biomass into an integrated allocation and economic decision-support model
(Dominic & Baidurah, 2025; Kamil et al., 2026). Consequently, there is a clear need for a data-driven
decision support system that leverages accessible meteorological feeds (such as Open-Meteo API) to trigger
timely soil-moisture informed field actions while optimizing FFB extraction allocation and net economic
returns for smallholders.

---

## Proposed Solution
PalmPOPT introduces a hybrid predictive analytics and decision-support platform that integrates weather
feeds (Rainfall, Temperature, and Weather Conditions such as sunny or overcast/cloudy) with soil moisture
indicators to generate timely action triggers. By monitoring soil moisture and weather conditions, the
system alerts smallholders when conditions are suitable or unsuitable for field actions related to nutrient
and chemical absorption (such as fertilizer and pesticide application), reducing input waste and timing
uncertainty. The solution deploys:
1. A Data Engineering & Trigger Pipeline: Processing rainfall, temperature, weather-condition
indicators (e.g., hot/dry vs. cloudy/wet), and soil moisture data to compute rolling/lagged indicators and
generate actionable triggers for smallholders.
2. An AI Predictive & Allocation Engine: Using machine learning models to forecast Fresh Fruit Bunch
(FFB) yield and extraction-related outputs (CPO and PKO) alongside optimization logic for product/FFB
allocation, with residual biomass/waste noted only at a high level without detailed calculations.
3. A Techno-Economic & Decision Dashboard: Translating predicted outputs, allocation decisions, and
associated costs into cash flow projections, gross revenue, and net economic returns (RM) through an
interactive web dashboard.

---

## Evidence of Problem
- **Evidence 1 (Yield Fluctuations & Climate Vulnerability):** Unpredictable rainfall patterns and prolonged dry or wet spells lead to significant yield variations in oil palm plantations, causing severe supply chain disruptions for downstream palm oil processing mills.
  - *Source / Citation:* Malaysian Palm Oil Board (MPOB) Annual Report & Yield Statistics Reports (2022–2024).
- **Evidence 2 (Fragmented Operational & Economic Analytics):** Conventional plantation management relies on disconnected spreadsheets for weather logging, fertilizer budgeting, and mill production tracking, making it impossible to perform dynamic financial forecasting based on real-time field parameters.
  - *Source / Citation:* Industry case studies on palm oil supply chain digitalization (SCOPUS-indexed sustainable agriculture literature, 2023).

---

## Initial Related Work / Existing Approaches
- **Study / Solution 1:** Manual Agronomic & Static Statistical Excel Models
  - *Source / Citation:* Standard plantation management record-keeping practices.
  - *Key Limitation:* Relies on historical averages; cannot process real-time weather forecasts, time-lagged precipitation interactions, or automated non-linear ML predictions.
- **Study / Solution 2:** Isolated Commercial Weather Station Monitoring Apps
  - *Source / Citation:* Agricultural IoT weather monitoring software platforms.
  - *Key Limitation:* Provides raw meteorological dashboards but lacks machine learning engines to translate weather trends into actionable downstream biomass output or net financial cash flow projections.
- **Study / Solution 3:** General-Purpose Generative AI Chatbots (e.g., ChatGPT / Claude)
  - *Source / Citation:* Commercial Foundation Models.
  - *Key Limitation:* Lack grounding in specific field-level soil/chemical data vectors, exhibit hallucination risks, and cannot execute deterministic mathematical techno-economic cash flow calculations.

---

## Engineering Gap / Limitation
Existing market approaches are either fragmented (separating weather telemetry from financial budgeting), dependent on static human estimation, or ungrounded in combined upstream-downstream agronomic data pipelines. There is a distinct technical gap in developing a unified **Data Pipeline-to-AI-to-Financial Engine** that ingests multi-source parameter streams (weather API + IoT soil/chemical logs) to predict both upstream harvest yields and downstream bio-valorization economics in real time.

---

## Project Objectives
- **O1:** To investigate a hybrid data ingestion and preprocessing pipeline that captures meteorological forecasts (Rainfall, Temperature via Open-Meteo API), field agronomic parameters (Soil Type, Drainage, Fertilizer/Pesticide inputs), MPOB PDF reports (processed via PaddleOCR and LayoutLM), and real-time IoT hardware telemetry (ESP32 sensors filtered using Isolation Forest)

- **O2:** To develop supervised and ensemble Machine Learning models optimized with primary milling mass balance formulas to accurately predict upstream FFB yields and downstream biomass conversion fractions (CPO, Kernel, EFB, PKS, and POME), validated using RMSE and MAE metrics.

- **O3:** To construct a techno-economic valuation and SciPy optimization engine integrated into an interactive dashboard and FastAPI backend, dynamically projecting operational cash flows, material OPEX, downstream product allocation, and net economic returns (RM) to assist plantation managers in strategic decision-making.

---

## Target Users
1. **Plantation Managers & Estate Supervisors:** Planning fertilizer application schedules, irrigation/drainage interventions, and labor allocation based on weather forecast analytics.
2. **Palm Oil Mill Operators & Supply Chain Managers:** Estimating incoming raw FFB tonnage and downstream biomass processing capacity (EFB, PKS, POME valorization).
3. **Agro-Commodity Executives & Financial Analysts:** Evaluating dynamic operational cash flow forecasts, material costs (OPEX), and net financial returns.

---

## Data Sources
- **Source 1 (Meteorological Data):** Open-Meteo / Malaysian Meteorological Department API — Historical and 7-day forecast data for daily precipitation (mm) and temperature (°C).
  - *URL:* https://open-meteo.com/
- **Source 2 (Material & Economic Cost Metrics):** Industry Market Price Reports — Historical price benchmarks for FFB (RM/Ton), fertilizers/pesticides (RM/Kg), and biomass by-products.

---

## Responsible AI Risks
- **Risk 1 — Hallucination / Overestimation Risk:** Machine learning models trained on incomplete weather historical data might overestimate harvest yields during extreme flood events, leading to incorrect financial budgeting.
- **Risk 2 — Data Drift & Climate Change Vulnerability:** Unprecedented weather anomalies driven by global climate change could cause data drift, reducing model accuracy if historical training sets are not continuously updated.
- **Risk 3 — Economic Discrepancy Risk:** Over-reliance on automated financial projections without validating current raw material market price fluctuations could impact operational OPEX calculations.

---

## Weekly Progress

| Week | Focus | Deliverable | Status |
| :--- | :--- | :--- | :---: |
| W1 | System map + project scope definition | `README.md` + `/docs` (Scope & System Map) | ✅ |
| W2 | Data engineering, SRS & architecture v1.0 | `week2_requirements.md` + Architecture | ✅ |
| W3 | Data pipeline implementation & EDA | Jupyter Notebooks + Preprocessing Pipeline | ✅ |
| W4 | Data quality & bias audit | [`week4_data_quality_report.md`](docs/week4_data_quality_report.md) | ⏳ |

- **Week 4 Quality-Gate Decision**: `[PENDING FINAL DECISION: PASS / CONDITIONAL PASS / FAIL]`
- **Outstanding Actions**: Finalise `docs/week4_data_quality_report.md` with actual Topic 3 metrics, manifest path verification, and quality-gate decision; clean PDF text/table extraction remnants and verify path alignment before Topic 5; export updated PDF for e-learning and commit verified changes to GitHub.
