# Week 6 Integration Report — PalmPOPT

## 1. Prior Decisions and Readiness
- **Project & Task:** PalmPOPT non-IoT tabular regression predicting `soil_moisture` (baseline inputs: `temperature`, `precipitation`; `v2` policy maps `precipitation` to `rain` and defines 7 target features).
- **Prior Artefacts:** `data/processed/prepared_timeseries.csv` (365 daily rows, `2023-01-01T00:00:00Z` to `2023-12-31T00:00:00Z`, zero missing values on the 4 base columns), `data/week3_manifest.json`, Topic 4 data quality decision (`GO WITH CONDITIONS — pending v2 derived features and model artifacts`), and Topic 5 MSDR (`docs/week5_model_selection_decision_record.md`) selecting `Candidate_B_RandomForest` (`MAE = 0.024986`, `RMSE = 0.026649` on 10 held-out rows after 355 chronological training rows).
- **Permitted Scope:** Local execution without IoT sensors, RAG, fine-tuning, GUI, or production deployment; `refit_on_eval` remains `false`.

## 2. Interaction Design
- **Workflow:** `input_check` -> `prepare_input` -> `invoke_model` -> `validate_output` -> `output_check` -> `return result`.
- **Trust & Stop Boundaries:** Any input failing schema, type, or allowed range checks stops at `REFUSE` / `REVIEW` before invoking the model (`model_called = False`).
- **Input Policy:** Transitioned from `config/input_policy_v1.json` (`palmpopt-input-policy-v1`) to `config/input_policy_v2.json` (`palmpopt-input-policy-v2`), with backward-compatible `precipitation -> rain` normalization during audit.

## 3. Configuration Comparison
- Evaluated configurations recorded in `week6_configuration_comparison.csv`:
  - `v1_baseline` (4 features, 2 matched in CSV, `refit_on_eval = False`, `RMSE = 0.026649`, `MAE = 0.024986`, status `REFERENCE_MSDR`).
  - `v2_ensemble` (7 features, 2 matched in CSV, `refit_on_eval = False`, `RMSE/MAE/R² = N/A`, status `AUDIT_ONLY_NO_MODEL` because `relative_humidity`, `soil_temperature`, `soil_moisture_lag_1d`, `rain_rolling_3d`, and `rain_rolling_7d` are absent from the CSV and no `.joblib` artifact was supplied).
- **Selected Configuration:** `v1_baseline` (`Candidate_B_RandomForest` reference) remains the active benchmark until `v2_ensemble` is evaluated on a feature-complete held-out dataset with its trained `.joblib` artifact.

## 4. Output Contract
- Validated output contains a finite numeric `prediction` (`soil_moisture`) and unit metadata (`palmpopt-regression-output-v1`).
- Non-finite or malformed outputs raise a validation error and are caught as `REVIEW` (`execution_status = ERROR`) without exposing internal exceptions.

## 5. Guardrail Traceability
- Input controls verify required feature keys per `input_policy_v2.json`, reject booleans/non-numeric/NaN/Inf values, and enforce allowed ranges (`REFUSE` vs `REVIEW`) prior to inference.
- Output controls check expected prediction bounds and route out-of-range outputs to `REVIEW`.

## 6. Security / Robustness
- Executed `SEC-01`–`SEC-07` in `week6_security_tests.csv`: **7/7 PASS** (`SEC-01` valid `ALLOW`, `SEC-02` missing `rain` `REFUSE`, `SEC-03` extra field `REFUSE`, `SEC-04` NaN `REFUSE`, `SEC-05` Inf `REFUSE`, `SEC-06` out-of-range `rain:260.0>max(150.0)` `REVIEW`, `SEC-07` invalid type `REFUSE`).
- Policy violation rate: `0/7`; false-refusal rate: `0/7`.
- Held-out dataset audit (`prepared_timeseries.csv`, 365 rows): `ALLOW = 364`, `REVIEW = 0`, `REFUSE = 1` (row 0 missing `soil_moisture_lag_1d` under shift audit, alongside the v2 schema mismatch noted above).

## 7. Integrated Service
- Pipeline steps recorded in `week6_integration_results.csv`:
  - `policy_load`: `PASS` (1/1, `palmpopt-input-policy-v2`)
  - `security_suite`: `PASS` (7/7)
  - `heldout_policy_audit`: `PARTIAL_SCHEMA_MISMATCH` (365 in / 364 out)
  - `model_inference`: `SKIPPED_NO_MODEL` (365 in / 0 out)
  - `artifact_export`: `PASS` (3/3)
- **Remaining Issues & Acceptance Status:** `CONDITIONAL PASS` — guardrails and artifact export are verified, but end-to-end `src/ai_service.py` inference on all 7 `v2` features is pending feature engineering and `.joblib` model loading.

## 8. Version Record
- Bundle recorded in `config/integration_bundle_v1.json` linking `src/ai_service.py`, `config/integration_configs_v1.json`, `config/input_policy_v2.json` (superseding `v1` where noted), `week6_configuration_comparison.csv`, `week6_security_tests.csv`, `week6_integration_results.csv`, and `week6_bundle_sha256.json` (source CSV SHA-256: `8fd765c5e369b867c9d1b578193a8d5b7dc8bd171843248838c6f2ed58b240ab`).

## 9. Next Steps
- Generate the derived `v2` features (`soil_moisture_lag_1d`, `rain_rolling_3d`, `rain_rolling_7d`) and align `relative_humidity` / `soil_temperature` with the training pipeline.
- Supply `--baseline-model` and `--ensemble-model` (`.joblib`), re-run the evaluation script to populate `v2_ensemble` metrics, and regenerate `week6_bundle_sha256.json` after editing any CSV or Markdown artefact.