from pathlib import Path

import joblib
import pandas as pd


MODEL_PATH = Path(__file__).resolve().parents[1] / "xgb_fraud_model.pkl"


def _load_model():
    if not MODEL_PATH.is_file():
        raise FileNotFoundError(
            f"Trained model not found at {MODEL_PATH}. "
            "Place the trusted model artifact at the repository root."
        )

    artifact = joblib.load(MODEL_PATH)
    if not isinstance(artifact, (tuple, list)) or len(artifact) != 2:
        raise ValueError(
            "The model artifact must contain (model, decision_threshold). "
            "Retrain/export the model using the project training pipeline."
        )

    model, threshold = artifact
    if not hasattr(model, "predict_proba"):
        raise TypeError("The loaded fraud model must implement predict_proba().")

    threshold = float(threshold)
    if not 0.0 <= threshold <= 1.0:
        raise ValueError("The model decision threshold must be between 0 and 1.")

    return model, threshold


model, best_threshold = _load_model()


def predict_fraud(input_data: pd.DataFrame):
    """Return binary fraud predictions and positive-class probabilities."""
    if input_data.empty:
        return [], []

    expected_features = getattr(model, "feature_names_in_", None)
    if expected_features is not None:
        missing = set(expected_features) - set(input_data.columns)
        if missing:
            raise ValueError(f"Missing model features: {sorted(missing)}")
        input_data = input_data.loc[:, list(expected_features)]

    probabilities = model.predict_proba(input_data)[:, 1]
    predictions = (probabilities >= best_threshold).astype(int)
    return predictions.tolist(), probabilities.tolist()
