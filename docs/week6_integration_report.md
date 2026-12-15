# Week 6 Integration Report — PalmPOPT

## 1. Prior Decisions and Readiness
- **Project & Task:** PalmPOPT non-IoT tabular regression predicting `soil_moisture` from `temperature` and `precipitation`.
- **Prior Artefacts:** `data/processed/prepared_timeseries.csv`, `data/week3_manifest.json`, Topic 4 data quality decision (`[isi status GO / GO WITH CONDITIONS]`), and Topic 5 MSDR (`docs/week5_model_selection_decision_record.md`) selecting `Candidate_B_RandomForest` (`MAE = 0.024986`, `RMSE = 0.026649` on 10 held-out rows after 355 chronological training rows).
- **Permitted Scope:** Local execution without IoT sensors, RAG, fine-tuning, GUI, or production deployment.

## 2. Interaction Design
- **Workflow:** `input_check` -> `prepare_input` -> `invoke_model` -> `validate_output` -> `output_check` -> `return result`.
- **Trust & Stop Boundaries:** Any input failing schema, type, or allowed range checks stops at `REFUSE` / `REVIEW` before invoking the model (`model_called = False`).
- **Input Policy:** Defined in `config/input_policy_v1.json` (`palmpopt-input-policy-v1`).

## 3. Configuration Comparison
- Three configurations (`v1_baseline`, `v2_boundary_review`, `v3_strict_operational`) were evaluated across the 10 Topic 5 items (30 planned executions) using `evaluation/week6_configuration_comparison.csv`.
- **Selected Configuration:** `[isi ID terpilih berdasarkan bukti A3]` — chosen based on task accuracy (`MAE`/`RMSE`), valid disposition/format, coverage, and local latency.

## 4. Output Contract
- Validated output contains a finite numeric `prediction` (`soil_moisture`) and unit metadata (`palmpopt-regression-output-v1`).
- Non-finite or malformed outputs raise a validation error and are caught as `REVIEW` (`execution_status = ERROR`) without exposing internal exceptions.

## 5. Guardrail Traceability
- Input controls verify required feature keys (`temperature`, `precipitation`), reject booleans/non-numeric/NaN/Inf values, and enforce allowed ranges prior to inference.
- Output controls check expected prediction bounds and route out-of-range outputs to `REVIEW`.

## 6. Security / Robustness
- Executed `S01`–`S04` (valid input, out-of-range/manipulated feature, extra/unauthorised field, valid boundary input) in `evaluation/week6_security_tests.csv`.
- Violation rate, false-refusal rate, leakage checks, and limitations are recorded from actual execution results (`[isi angka numerator/denominator sebenar]`).

## 7. Integrated Service
- Consolidated into `src/ai_service.py` and re-tested on the 10 baseline items plus security cases (`evaluation/week6_integration_results.csv`).
- Remaining issues and acceptance status: `[isi status sebenar selepas ujian C2]`.

## 8. Version Record
- Bundle recorded in `config/integration_bundle_v1.json` linking `src/ai_service.py`, `config/integration_configs_v1.json`, `config/input_policy_v1.json`, and evaluation CSVs.

## 9. Next Steps
- Next milestone towards the AI Engineering Showcase: `[isi langkah seterusnya selepas ujian C2/C3]`.