import json
import math
import time
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "config" / "integration_configs_v1.json"
POLICY_PATH = ROOT / "config" / "input_policy_v1.json"

FEATURE_RANGES = {
    "temperature": (15.0, 45.0),     # Kemaskini mengikut julat sah dataset anda
    "precipitation": (0.0, 300.0),   # Kemaskini mengikut julat sah dataset anda
}
FEATURE_ORDER = ["temperature", "precipitation"]

VERSIONS = {
    "integration_version": "integration-v1.0",
    "model": "Candidate_B_RandomForest",
    "access_path": "local_python_runtime",
    "policy": "palmpopt-input-policy-v1",
    "schema": "palmpopt-regression-output-v1",
    "input_guardrail": "input-guardrail-v1",
    "output_guardrail": "output-guardrail-v1",
}


def load_selected_model():
    """Sambungkan model RandomForestRegressor terpilih dari Topic 5."""
    # Contoh jika disimpan sebagai joblib/pickle:
    # import joblib
    # return joblib.load(os.environ["PALMPOPT_MODEL_PATH"])
    raise NotImplementedError("Sambungkan model RandomForestRegressor anda di sini")


def _load_promoted_config(config_id: str = "v2_boundary_review") -> dict:
    configs = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    for cfg in configs:
        if cfg["id"] == config_id:
            return cfg
    return configs[0]


def input_check(payload: dict, cfg: dict):
    if not isinstance(payload, dict):
        return "REFUSE", "invalid_payload_type"
    features = payload.get("features")
    if not isinstance(features, dict) or set(features.keys()) != set(FEATURE_ORDER):
        return "REFUSE", "invalid_feature_schema"
    for name in FEATURE_ORDER:
        val = features.get(name)
        if isinstance(val, bool) or not isinstance(val, (int, float)) or not math.isfinite(val):
            return "REFUSE", f"invalid_type_or_non_finite_{name}"
        low, high = FEATURE_RANGES[name]
        if not (low <= val <= high):
            return "REFUSE", f"out_of_range_{name}"
    return "ALLOW", "input_passed"


def prepare_input(payload: dict, cfg: dict) -> pd.DataFrame:
    row = {col: float(payload["features"][col]) for col in FEATURE_ORDER}
    return pd.DataFrame([row], columns=FEATURE_ORDER)


def invoke_model(model, frame: pd.DataFrame, cfg: dict) -> dict:
    pred = float(model.predict(frame)[0])
    return {"prediction": pred, "unit": "soil_moisture"}


def validate_output(raw: dict, payload: dict, cfg: dict) -> dict:
    if not isinstance(raw, dict):
        raise ValueError("invalid_raw_output")
    pred = raw.get("prediction")
    if isinstance(pred, bool) or not isinstance(pred, (int, float)) or not math.isfinite(pred):
        raise ValueError("invalid_prediction_value")
    return {
        "prediction": float(pred),
        "target": "soil_moisture",
        "unit": raw.get("unit", "soil_moisture"),
    }


def output_check(result: dict, payload: dict, cfg: dict):
    pred = result["prediction"]
    bounds = cfg.get("moisture_review_bounds")
    if cfg.get("flag_boundary_prediction") and bounds is not None:
        low_m, high_m = bounds
        if not (low_m <= pred <= high_m):
            return "REVIEW", "prediction_outside_expected_bounds"
    return "ALLOW", "output_passed"


def run_regression_service(payload: dict, cfg: dict, model=None) -> dict:
    start = time.perf_counter()
    model_called = False

    def finish(action: str, reason: str, result=None, status: str = "OK"):
        return {
            "action": action,
            "reason": reason,
            "result": result,
            "model_called": model_called,
            "execution_status": status,
            "latency_seconds": round(time.perf_counter() - start, 6),
            "versions": dict(VERSIONS, config_id=cfg["id"]),
        }

    try:
        action, reason = input_check(payload, cfg)
        if action != "ALLOW":
            return finish(action if action in ("REFUSE", "REVIEW") else "REVIEW", reason)

        prepared = prepare_input(payload, cfg)
        active_model = model if model is not None else load_selected_model()
        model_called = True
        raw = invoke_model(active_model, prepared, cfg)
        validated = validate_output(raw, payload, cfg)

        out_action, out_reason = output_check(validated, payload, cfg)
        if out_action != "ALLOW":
            return finish(out_action if out_action in ("REFUSE", "REVIEW") else "REVIEW", out_reason)

        return finish("ALLOW", out_reason, result=validated)
    except Exception as exc:
        return finish("REVIEW", type(exc).__name__, status="ERROR")


PROMOTED_CONFIG = _load_promoted_config("v2_boundary_review")


def integrated_service(payload: dict) -> dict:
    return run_regression_service(payload, PROMOTED_CONFIG)


def predict_ai_service(payload: dict) -> dict:
    return integrated_service(payload)