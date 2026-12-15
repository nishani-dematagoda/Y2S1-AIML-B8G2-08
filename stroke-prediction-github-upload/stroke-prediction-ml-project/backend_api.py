"""
Stroke Risk — application backend.

Serves the model exported by
Stroke_Risk_Separate_6_Models_Select_Best.ipynb
(results/best_stroke_model.pkl) to the web frontend.

Install:
    pip install flask flask-cors numpy pandas joblib shap scikit-learn

Run:
    python backend_api.py
Then open index.html through a local web server (not file://), e.g.:
    python -m http.server 5501

The exported bundle is expected to contain:
    pipeline   : sklearn Pipeline(imputer -> scaler -> classifier), already fitted
    features   : list of the 15 model feature names (order matters)
    clf_name   : human-readable name of the selected algorithm
    metrics    : (optional) dict of the winning model's validation/test metrics
    background : (optional) DataFrame of raw training rows, used to explain
                 non-tree models (SVM / KNN / logistic) with SHAP
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
import pandas as pd
import joblib
import shap
import os

app = Flask(__name__)
CORS(app)

MODEL_PATH = os.path.join("results", "best_stroke_model.pkl")

# Fallback feature order (the bundle's own list is authoritative when present).
FEATURES = [
    "Average Glucose Level", "Stress Levels", "Body Mass Index (BMI)",
    "Cholesterol_Ratio", "LDL", "Age", "MAP", "Pulse_Pressure", "Systolic_BP",
    "HDL", "Diastolic_BP", "Symptom_Count", "Alcohol Intake", "Smoking Status",
    "Physical Activity",
]

# The web form sends these category labels; the ordinal codes match the notebook.
ALCOHOL_MAP = {"None": 0, "Low": 1, "Moderate": 2, "High": 3}
SMOKING_MAP = {"Never": 0, "Former": 1, "Current": 2}
ACTIVITY_MAP = {"Low": 0, "Moderate": 1, "High": 2}

READABLE = {
    "Average Glucose Level": "Average Glucose Level",
    "Stress Levels": "Stress Level",
    "Body Mass Index (BMI)": "BMI",
    "Cholesterol_Ratio": "LDL / HDL Ratio",
    "LDL": "LDL Cholesterol",
    "Age": "Age",
    "MAP": "Mean Arterial Pressure",
    "Pulse_Pressure": "Pulse Pressure",
    "Systolic_BP": "Systolic Blood Pressure",
    "HDL": "HDL Cholesterol",
    "Diastolic_BP": "Diastolic Blood Pressure",
    "Symptom_Count": "Reported Symptoms",
    "Alcohol Intake": "Alcohol Intake",
    "Smoking Status": "Smoking Status",
    "Physical Activity": "Physical Activity",
}

CLINICAL_NOTE = {
    "Average Glucose Level": "elevated blood sugar is linked to vascular damage",
    "Stress Levels": "chronic stress raises blood pressure and heart strain",
    "Body Mass Index (BMI)": "higher BMI adds strain on the heart",
    "Cholesterol_Ratio": "a high LDL-to-HDL ratio signals plaque build-up risk",
    "LDL": "elevated LDL promotes arterial plaque",
    "Age": "cardiovascular risk rises naturally with age",
    "MAP": "a high mean arterial pressure means sustained pressure on arteries",
    "Pulse_Pressure": "a wide pulse pressure is a marker of arterial stiffness",
    "Systolic_BP": "high systolic pressure is a major risk factor",
    "HDL": "low HDL reduces protective clearance",
    "Diastolic_BP": "elevated diastolic pressure increases cardiac workload",
    "Symptom_Count": "more concurrent symptoms suggest an active problem",
    "Alcohol Intake": "higher intake raises blood pressure and triglyceride levels",
    "Smoking Status": "smoking accelerates arterial damage",
    "Physical Activity": "lower activity is associated with poorer cardiovascular health",
}

_state = {"loaded": False}


def _preprocess(model, X, features):
    """Apply every pipeline step except the final classifier (imputer + scaler)."""
    Xt = X
    for _, step in model.steps[:-1]:
        Xt = step.transform(Xt)
    return pd.DataFrame(np.asarray(Xt), columns=features)


def _positive_proba_fn(clf):
    """Return f(scaled DataFrame) -> P(Stroke) as a 1-D array."""
    if hasattr(clf, "predict_proba"):
        return lambda d: np.asarray(clf.predict_proba(d))[:, 1]
    return lambda d: 1.0 / (1.0 + np.exp(-np.asarray(clf.decision_function(d))))


def _build_explainer(clf, background):
    """Pick the SHAP explainer that matches the selected algorithm.

    The notebook may export any of six models; only tree models support the
    fast TreeExplainer, so fall back to Linear/Kernel as appropriate.
    """
    from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
    from sklearn.tree import DecisionTreeClassifier
    from sklearn.linear_model import LogisticRegression

    tree_types = (RandomForestClassifier, GradientBoostingClassifier,
                  DecisionTreeClassifier)

    if isinstance(clf, tree_types):
        return shap.TreeExplainer(clf)
    if isinstance(clf, LogisticRegression):
        return shap.LinearExplainer(clf, background)

    # SVM / KNN: model-agnostic KernelExplainer on a small background sample.
    # Keep the background and nsamples small so a web request explains in ~1-2s
    # instead of the ~90s the SHAP defaults would cost on an SVC.
    bg = background.iloc[:20]
    return shap.KernelExplainer(_positive_proba_fn(clf), bg)


def load_artifacts():
    if _state["loaded"]:
        return _state

    bundle = joblib.load(MODEL_PATH)
    model = bundle["pipeline"]
    features = list(bundle.get("features", FEATURES))
    clf = model.steps[-1][1]

    # Background sample (in the classifier's scaled input space) for SHAP.
    bg = bundle.get("background")
    if bg is not None:
        background = _preprocess(model, bg[features].astype(float), features)
    else:
        # Synthetic local background around the standardized mean (0) if the
        # bundle was exported without one (e.g. straight from the notebook).
        n = len(features)
        rows = [np.zeros(n)]
        for i in range(n):
            for s in (1.0, -1.0):
                r = np.zeros(n); r[i] = s; rows.append(r)
        background = pd.DataFrame(rows, columns=features)

    explainer = _build_explainer(clf, background)

    _state.update({
        "loaded": True, "model": model, "clf": clf, "features": features,
        "explainer": explainer, "background": background,
        "clf_name": bundle.get("clf_name", "model"),
        "best_params": bundle.get("best_params", {}),
        "metrics": bundle.get("metrics", {}),
    })
    return _state


def engineer_features(raw):
    sbp = float(raw["sbp"])
    dbp = float(raw["dbp"])
    height_m = float(raw["height"]) / 100.0
    bmi = float(raw["weight"]) / (height_m ** 2) if height_m else float("nan")
    pulse_pressure = sbp - dbp
    map_val = dbp + pulse_pressure / 3.0
    hdl = float(raw["hdl"])
    ldl = float(raw["ldl"])
    chol_ratio = ldl / hdl if hdl else float("nan")
    symptom_count = int(sum(1 for v in raw.get("symptoms", {}).values() if v))

    engineered = {
        "Average Glucose Level": float(raw["glucose"]),
        "Stress Levels": float(raw["stress"]),
        "Body Mass Index (BMI)": bmi,
        "Cholesterol_Ratio": chol_ratio,
        "LDL": ldl,
        "Age": float(raw["age"]),
        "MAP": map_val,
        "Pulse_Pressure": pulse_pressure,
        "Systolic_BP": sbp,
        "HDL": hdl,
        "Diastolic_BP": dbp,
        "Symptom_Count": float(symptom_count),
        "Alcohol Intake": float(ALCOHOL_MAP[raw["alcohol"]]),
        "Smoking Status": float(SMOKING_MAP[raw["smoking"]]),
        "Physical Activity": float(ACTIVITY_MAP[raw["activity"]]),
    }
    return engineered


def attribute(state, X_raw):
    """Return per-feature attributions toward the positive (Stroke) class."""
    features = state["features"]
    X_scaled = _preprocess(state["model"], X_raw[features], features)
    explainer = state["explainer"]

    if isinstance(explainer, shap.KernelExplainer):
        # Cap nsamples: the SHAP default ("auto" ~ 2078) makes an SVC request
        # take ~90s; 150 keeps it interactive with negligible quality loss.
        vals = np.asarray(explainer.shap_values(X_scaled, nsamples=150, silent=True))
    else:
        out = explainer(X_scaled)
        # TreeExplainer returns an Explanation; LinearExplainer a raw array.
        vals = np.asarray(getattr(out, "values", out))

    if vals.ndim == 3:            # binary classifier: keep positive class
        vals = vals[..., -1]
    return vals[0]


def risk_band(pct):
    if pct < 25:
        return "Low"
    if pct < 50:
        return "Moderate"
    if pct < 75:
        return "High"
    return "Very High"


@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "model_exists": os.path.exists(MODEL_PATH)})


@app.get("/api/model")
def model_info():
    try:
        state = load_artifacts()
        return jsonify({
            "clf_name": state["clf_name"],
            "features": state["features"],
            "best_params": state["best_params"],
            "metrics": state["metrics"],
        })
    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


@app.post("/api/predict")
def predict():
    try:
        state = load_artifacts()
        features = state["features"]
        model = state["model"]

        raw = request.get_json(force=True)
        engineered = engineer_features(raw)
        X_raw = pd.DataFrame([engineered], columns=features)

        if hasattr(model, "predict_proba"):
            risk_pct = float(model.predict_proba(X_raw)[0][1]) * 100.0
        else:  # e.g. an SVM exported without probability estimates
            score = float(model.decision_function(X_raw)[0])
            risk_pct = 100.0 / (1.0 + np.exp(-score))

        band = risk_band(risk_pct)
        shap_vals = attribute(state, X_raw)

        contrib = pd.DataFrame({
            "feature": features,
            "value": [engineered[f] for f in features],
            "shap": shap_vals,
        })
        top_risk = contrib.sort_values("shap", ascending=False).head(5)
        top_protect = contrib.sort_values("shap", ascending=True).head(3)

        risk_factors = [{
            "name": READABLE[r.feature], "value": float(r.value),
            "shap": float(r.shap), "note": CLINICAL_NOTE[r.feature],
        } for r in top_risk.itertuples() if r.shap > 0]

        protective_factors = [{
            "name": READABLE[r.feature], "value": float(r.value),
            "shap": float(r.shap), "note": CLINICAL_NOTE[r.feature],
        } for r in top_protect.itertuples() if r.shap < 0]

        drivers = ", ".join(x["name"] for x in risk_factors) or "no single dominant factor"
        if risk_pct >= 50:
            summary = (
                f"Your profile most closely resembles patients with a positive stroke "
                f"diagnosis in the training data. The estimated score is {risk_pct:.1f}% "
                f"and is influenced by {drivers}. Discuss these values with a qualified physician."
            )
        else:
            summary = (
                f"Your profile most closely resembles patients without a positive stroke "
                f"diagnosis in the training data. The estimated score is {risk_pct:.1f}% "
                f"and is influenced by {drivers}. Continue monitoring your health measurements over time."
            )

        return jsonify({
            "risk_pct": risk_pct,
            "band": band,
            "model": state["clf_name"],
            "derived": engineered,
            "risk_factors": risk_factors,
            "protective_factors": protective_factors,
            "summary": summary,
        })

    except Exception as exc:
        return jsonify({"error": str(exc)}), 500


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=8000, debug=False, use_reloader=False)
