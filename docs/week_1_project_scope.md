# Lab 1: Project Scope — PalmPOPT

**Project Name:** PalmPOPT  
**Domain:** Agricultural AI Engineering / Smart Plantation & Biomass Valorization  

---

### 1. Problem Statement
Oil palm smallholders and plantation operators face significant productivity and financial volatility due to unpredictable rainfall fluctuations, ambient temperature stress, and suboptimal soil moisture conditions (Delgado et al., 2024). In oil palm cultivation, maintaining adequate soil water availability is critical not only for Fresh Fruit Bunch (FFB) development and oil extraction potential, but also for ensuring effective nutrient uptake from fertilizers and field chemical applications (Delgado et al., 2024; Sham et al., 2024). When fertilizers or agrochemicals are applied during excessively dry periods or ahead of heavy rainfall, nutrient absorption is impaired and substantial input losses occur through surface run-off and deep percolation, directly reducing fertilizer use efficiency and increasing operational costs (Sham et al., 2024).

Despite these agroclimatic dependencies, smallholders largely rely on static, calendar-based schedules rather than real-time meteorological triggers to guide field interventions and resource allocation (Kamil et al., 2026). Furthermore, existing workflows rarely link agroclimatic FFB yield forecasts with downstream extraction calculations specifically Crude Palm Oil (CPO) and Palm Kernel Oil (PKO) recovery, alongside brief consideration of residual biomass into an integrated allocation and economic decision-support model (Dominic & Baidurah, 2025; Kamil et al., 2026). Consequently, there is a clear need for a data-driven decision support system that leverages accessible meteorological feeds (such as Open-Meteo API) to trigger timely soil-moisture informed field actions while optimizing FFB extraction allocation and net economic returns for smallholders.



### 2. Evidence of the Problem
* **Evidence 1:** Unpredictable rainfall patterns and prolonged dry or wet spells lead to significant yield variations in oil palm plantations, causing severe supply chain disruptions for downstream processing mills.
  * *Source / citation:* Malaysian Palm Oil Board (MPOB) Annual Report & Yield Statistics Reports (2022–2024).
* **Evidence 2:** Conventional plantation management relies on disconnected spreadsheets for weather logging, fertilizer/pesticide budgeting, and mill production tracking, making it difficult to link upstream yield forecasts with downstream mass balance, OPEX, and net economic return projections.
  * *Source / citation:* Industry case studies on palm oil supply chain digitalization (SCOPUS-indexed sustainable agriculture literature, 2023).

### 3. Initial Related Work (at least 3)
* **Study / solution 1:** Manual Agronomic & Static Statistical Excel Models
  * *Source / citation:* Standard plantation management record-keeping practices.
  * *Key limitation:* Relies on static averages or manual spreadsheets; cannot easily model non-linear multi-parameter interactions across weather, soil, and agronomic logs or automate multi-constraint optimization
* **Study / solution 2:** Isolated Weather & Agronomic Monitoring Dashboards
  * *Source / citation:* Agricultural meteorological and farm management software platforms
  * *Key limitation:* Displays environmental or field records separately without linking FFB yield forecasts to primary milling mass balance formulas
* **Study / solution 3:** General-Purpose Generative AI Chatbots (e.g., ChatGPT / Claude)
  * *Source / citation:* Commercial Foundation Models.
  * *Key limitation:* Lack grounding in structured agronomic/MPOB datasets, exhibit hallucination risks, and cannot execute reproducible supervised ensemble regression (`RMSE`, `MAE`, `R²`) or constrained numerical optimization (`SciPy`)

### 4. Engineering Gap / Limitation
Existing market approaches are either fragmented—separating weather and field monitoring from financial budgeting—or dependent on static human estimation rather than integrated operational workflows. There is a distinct technical gap in developing a unified Data Pipeline-to-AI-to-Financial Engine that ingests weather API feeds and soil moisture indicators to generate timely fertilizer and pesticide action triggers while predicting Fresh Fruit Bunch (FFB) yields, CPO/PKO extraction allocation, and net economic returns.

### 5. Initial Project Objectives (2–3)
* **O1:** To identify weather conditions (rainfall, temperature, and weather type such as sunny or overcast) and soil moisture thresholds that trigger timely fertilizer and pesticide application for effective uptake by oil palm smallholders

* **O2:** To analyze the relationship between weather/soil moisture indicators, predicted Fresh Fruit Bunch (FFB) yield, and downstream extraction allocation (CPO and PKO) to support smallholder decision-making.
  
* **O3:** To propose a decision-support framework and economic allocation model that translates FFB yield and extraction outputs into projected financial returns for smallholders (with residual biomass noted only at a high level).


### 6. Target Users
Undergraduate researchers, plantation managers, estate supervisors, and palm oil mill operational planners.

### 7. Data Sources (at least 2)
* **Source 1:** Open-Meteo API — Historical and forecast meteorological parameters including rainfall, temperature, relative humidity, solar radiation, and wind speed — *URL:* https://open-meteo.com/
* **Source 2:** MPOB Statistical & Agronomic Reports / Guidelines — Reference records for OER, KER, FFB yield benchmarks, and biomass conversion ratios — *URL:* https://www.mpob.gov.my/
* **Source 3:** Field & Agronomic Logs — Plantation records for soil type, drainage quality, fertilizer type/rate, and pesticide/herbicide inputs

### 8. Similar to EduAdvisor
Shares a structured parameter-driven advisory approach, utilizing a modular AI architecture (Data Ingestion & Preprocessing $\rightarrow$ Predictive & Analytical Engine $\rightarrow$ Optimization/Valuation $\rightarrow$ UI Dashboard) to deliver automated, reliable decision support to end users

### 9. Different from EduAdvisor
EduAdvisor focuses on static text document retrieval (RAG) for university course advising, whereas PalmPOPT processes numerical/tabular meteorological, agronomic, and MPOB data to execute ensemble machine learning regression, milling mass balance calculations, and constrained SciPy techno-economic optimization

### 10. Responsible AI Risks (at least 2)
* **Risk 1 — Overestimation / Hallucination Risk:** Models trained on incomplete historical weather or MPOB logs might project unrealistic yield or economic return spikes, leading plantation managers into inaccurate budgeting and resource allocation.
* **Risk 2 — Data Drift & Climate Vulnerability:** Climate shifts and evolving agronomic practices can cause data drift over time, reducing model accuracy (`RMSE`, `MAE`, `R²`) and potentially misinforming estate and mill planning
