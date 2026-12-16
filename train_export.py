"""
Fast local reproduction of the notebook export.

Produces results/best_stroke_model.pkl in the SAME bundle schema written by
Stroke_Risk_Separate_6_Models_Select_Best.ipynb, so backend_api.py can serve it.
Running the real notebook (e.g. in Colab) produces an identical-format artifact
that you can drop in place of this one — the app does not care which produced it.

Faithful to the notebook:
  - same 15 FEATURES and feature engineering
  - same Pipeline(imputer -> scaler -> classifier) per model
  - same train/test split (0.20, seed 42, stratified)
  - same 5-fold StratifiedKFold, scoring="roc_auc", n_jobs=1
  - same selection rule: sort by Validation_ROC_AUC then Test_Recall (desc)
  - same bundle keys: pipeline/features/clf_name/class_names/best_params/metrics

Local speed / stability differences (do not change the selected artifact format):
  - The SVM grid is trimmed to C=1, gamma="scale" and fit on a stratified
    5,000-row subsample, because SVC(probability=True) runs an extra internal
    cross-validation and is very slow on 12,000 rows.
  - A "background" sample is added to the bundle so the backend can explain the
    model with SHAP. The notebook omits it; the backend falls back to a synthetic
    background when it is absent, so either artifact works.
"""
import json
import time
import warnings
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split, StratifiedKFold, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier
from sklearn.svm import SVC
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, roc_auc_score)

warnings.filterwarnings("ignore")
RANDOM_STATE = 42
np.random.seed(RANDOM_STATE)

HERE = Path(__file__).resolve().parent
DATA_PATH = HERE / "stroke_prediction_dataset.csv"
RESULTS_DIR = HERE / "results"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)

FEATURES = [
    "Average Glucose Level", "Stress Levels", "Body Mass Index (BMI)",
    "Cholesterol_Ratio", "LDL", "Age", "MAP", "Pulse_Pressure", "Systolic_BP",
    "HDL", "Diastolic_BP", "Symptom_Count", "Alcohol Intake", "Smoking Status",
    "Physical Activity",
]

ALCOHOL_MAP = {"Never": 0, "Rarely": 1, "Social Drinker": 2, "Frequent Drinker": 3}
SMOKING_MAP = {"Non-smoker": 0, "Formerly Smoked": 1, "Currently Smokes": 2}
ACTIVITY_MAP = {"Low": 0, "Moderate": 1, "High": 2}


def build_dataset(raw_df):
    data = raw_df.copy()
    data["Symptoms"] = data["Symptoms"].fillna("No Symptoms")
    data["Alcohol Intake"] = data["Alcohol Intake"].map(ALCOHOL_MAP)
    data["Smoking Status"] = data["Smoking Status"].map(SMOKING_MAP)
    data["Physical Activity"] = data["Physical Activity"].map(ACTIVITY_MAP)

    bp = data["Blood Pressure Levels"].astype(str).str.split("/", expand=True)
    data["Systolic_BP"] = pd.to_numeric(bp[0], errors="coerce")
    data["Diastolic_BP"] = pd.to_numeric(bp[1], errors="coerce")
    data["Pulse_Pressure"] = data["Systolic_BP"] - data["Diastolic_BP"]
    data["MAP"] = data["Diastolic_BP"] + data["Pulse_Pressure"] / 3.0

    data["HDL"] = pd.to_numeric(
        data["Cholesterol Levels"].astype(str).str.extract(r"HDL:\s*(\d+)")[0], errors="coerce")
    data["LDL"] = pd.to_numeric(
        data["Cholesterol Levels"].astype(str).str.extract(r"LDL:\s*(\d+)")[0], errors="coerce")
    data["Cholesterol_Ratio"] = data["LDL"] / data["HDL"].replace(0, np.nan)

    data["Symptom_Count"] = data["Symptoms"].apply(
        lambda v: 0 if str(v) == "No Symptoms" else len(set(str(v).split(", "))))

    y = data["Diagnosis"].map({"No Stroke": 0, "Stroke": 1})
    X = data[FEATURES].astype(float)
    return X, y.astype(int)


def base_pipeline(clf):
    # Step names match the notebook: imputer -> scaler -> classifier
    return Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
        ("classifier", clf),
    ])


def main():
    df = pd.read_csv(DATA_PATH, na_values=["", " ", "NA", "N/A", "null"]).drop_duplicates()
    X, y = build_dataset(df)
    print("X:", X.shape, "| stroke rate:", round(float(y.mean()), 4))

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.20, random_state=RANDOM_STATE, stratify=y)

    cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=RANDOM_STATE)

    specs = [
        ("Logistic Regression",
         base_pipeline(LogisticRegression(max_iter=2000, random_state=RANDOM_STATE)),
         {"classifier__C": [0.01, 0.1, 1, 10]}, False),
        ("Decision Tree",
         base_pipeline(DecisionTreeClassifier(class_weight="balanced", random_state=RANDOM_STATE)),
         {"classifier__criterion": ["gini", "entropy"], "classifier__max_depth": [5, 10, None],
          "classifier__min_samples_split": [2, 10], "classifier__min_samples_leaf": [1, 5]}, False),
        ("Random Forest",
         base_pipeline(RandomForestClassifier(class_weight="balanced", random_state=RANDOM_STATE, n_jobs=1)),
         {"classifier__n_estimators": [200, 400], "classifier__max_depth": [None, 12],
          "classifier__min_samples_split": [2, 5]}, False),
        ("SVM",
         base_pipeline(SVC(probability=True, class_weight="balanced", random_state=RANDOM_STATE, cache_size=1000)),
         {"classifier__C": [1], "classifier__kernel": ["rbf"], "classifier__gamma": ["scale"]}, True),
        ("KNN",
         base_pipeline(KNeighborsClassifier()),
         {"classifier__n_neighbors": [5, 11, 21, 31], "classifier__weights": ["uniform", "distance"]}, False),
        ("Gradient Boosting",
         base_pipeline(GradientBoostingClassifier(random_state=RANDOM_STATE)),
         {"classifier__n_estimators": [100, 200], "classifier__learning_rate": [0.05, 0.1],
          "classifier__max_depth": [2, 3]}, False),
    ]

    # Stratified subsample used only for the (slow) SVM search.
    X_svm, _, y_svm, _ = train_test_split(
        X_train, y_train, train_size=5000, random_state=RANDOM_STATE, stratify=y_train)

    rows = []
    trained_models, best_parameters = {}, {}

    for name, pipe, grid, use_subsample in specs:
        Xtr, ytr = (X_svm, y_svm) if use_subsample else (X_train, y_train)
        t0 = time.time()
        search = GridSearchCV(pipe, grid, cv=cv, scoring="roc_auc", n_jobs=1)
        search.fit(Xtr, ytr)
        elapsed = time.time() - t0
        best = search.best_estimator_

        trained_models[name] = best
        best_parameters[name] = search.best_params_

        y_pred = best.predict(X_test)
        y_prob = best.predict_proba(X_test)[:, 1]

        rows.append({
            "Model": name,
            "Validation_ROC_AUC": search.best_score_,
            "Test_Accuracy": accuracy_score(y_test, y_pred),
            "Test_Precision": precision_score(y_test, y_pred, zero_division=0),
            "Test_Recall": recall_score(y_test, y_pred, zero_division=0),
            "Test_F1": f1_score(y_test, y_pred, zero_division=0),
            "Test_ROC_AUC": roc_auc_score(y_test, y_prob),
            "Training_Time_Sec": elapsed,
        })
        print(f"{name:20s} done in {elapsed:6.1f}s | CV ROC-AUC="
              f"{search.best_score_:.4f} | best={search.best_params_}")

    # Selection rule identical to the notebook.
    comparison = (pd.DataFrame(rows)
                  .sort_values(["Validation_ROC_AUC", "Test_Recall"], ascending=False)
                  .reset_index(drop=True))
    comparison.round(4).to_csv(RESULTS_DIR / "six_model_comparison.csv", index=False)

    best_row = comparison.iloc[0]
    best_model_name = best_row["Model"]
    best_model = trained_models[best_model_name]

    print("\n=== SELECTED BEST MODEL:", best_model_name, "===")
    print(comparison.round(4).to_string(index=False))

    background = X_train.sample(n=min(100, len(X_train)), random_state=RANDOM_STATE)

    bundle = {
        "pipeline": best_model,
        "features": FEATURES,
        "clf_name": best_model_name,
        "class_names": {0: "No Stroke", 1: "Stroke"},
        "best_params": best_parameters[best_model_name],
        "metrics": best_row.to_dict(),
        "background": background,
    }
    model_path = RESULTS_DIR / "best_stroke_model.pkl"
    joblib.dump(bundle, model_path)

    with open(RESULTS_DIR / "best_model_summary.json", "w") as f:
        json.dump({
            "best_model": best_model_name,
            "best_parameters": best_parameters[best_model_name],
            "metrics": best_row.to_dict(),
        }, f, indent=2, default=str)

    print("\nExported:", model_path)


if __name__ == "__main__":
    main()
