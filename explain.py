import pandas as pd

def get_shap_explanation(model, input_scaled, feature_names):

    coefficients = model.coef_[0]
    input_values = input_scaled[0]

    impacts = coefficients * input_values

    explanation_df = pd.DataFrame({
        "feature": feature_names,
        "impact": impacts
    })

    explanation_df["abs_impact"] = explanation_df["impact"].abs()

    top_features = explanation_df.sort_values(
        by="abs_impact",
        ascending=False
    ).head(3)

    reasons = []

    for _, row in top_features.iterrows():
        effect = "decresed risk" if row["impact"] > 0 else "incresed risk"

        reasons.append({
            "feature": row["feature"],
            "impact": round(float(row["impact"]), 3),
            "effect": effect
        })

    return reasons