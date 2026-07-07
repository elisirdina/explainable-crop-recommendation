import pandas as pd

from data_loader import (
    load_model_components,
    load_reference_tables,
    find_crop_image,
)
from interpretation import (
    FEATURE_NAMES,
    PARAMETER_LABELS,
    get_dominant_parameters,
    generate_rule_interpretation,
    generate_ecocrop_comparison,
    generate_agronomic_interpretation,
    generate_overall_interpretation,
    generate_input_fao_comparison,
)

class ExplainableCropRecommender:
    """
    Main prototype engine.

    This class integrates:
    1. Optimized Random Forest model
    2. Saved scaler
    3. Saved label encoder
    4. Complete extracted rule frequency table
    5. Representative rule frequency table
    6. FAO Ecocrop reference table
    7. Agronomic interpretation functions
    """

    def __init__(self):
        self.model, self.scaler, self.encoder = load_model_components()
        self.freq_df, self.rep_freq_df, self.ecocrop_df = load_reference_tables()

    # ============================================================
    # Prediction functions
    # ============================================================
    def decode_class_label(self, class_value):
        """
        Decode model class label.

        If the model already stores crop names, return them directly.
        If the model stores encoded numeric labels, decode them using LabelEncoder.
        """

        if isinstance(class_value, str):
            return class_value.lower().strip()

        return self.encoder.inverse_transform([class_value])[0].lower().strip()

    def predict_crop(self, user_input):
        """
        Predict the single highest-probability crop.
        Retained for compatibility with earlier prototype version.
        """

        input_df = pd.DataFrame([user_input], columns=FEATURE_NAMES)
        input_scaled = self.scaler.transform(input_df)

        pred = self.model.predict(input_scaled)[0]

        if isinstance(pred, str):
            return pred.lower().strip()

        return self.encoder.inverse_transform([pred])[0].lower().strip()

    def predict_top_crops(self, user_input, top_n=3):
        """
        Predict top N crop recommendations using Random Forest probability scores.

        Random Forest normally returns only the highest-probability class through predict().
        This method uses predict_proba() so the prototype can show alternative crops that
        were also considered by the model.
        """

        if not hasattr(self.model, "predict_proba"):
            raise AttributeError("The saved model does not support predict_proba().")

        input_df = pd.DataFrame([user_input], columns=FEATURE_NAMES)
        input_scaled = self.scaler.transform(input_df)

        probabilities = self.model.predict_proba(input_scaled)[0]
        class_labels = self.model.classes_

        top_indices = sorted(
            range(len(probabilities)),
            key=lambda index: probabilities[index],
            reverse=True,
        )[:top_n]

        top_crops = []

        for rank, index in enumerate(top_indices, start=1):
            crop_name = self.decode_class_label(class_labels[index])

            top_crops.append({
                "rank": rank,
                "crop": crop_name,
                "probability": float(probabilities[index]),
            })

        return top_crops

    # ============================================================
    # Retrieval functions
    # ============================================================
    def get_crop_frequency(self, crop_name):
        """
        Retrieve parameter frequency from the complete extracted rule set.
        """

        crop_key = crop_name.lower().strip()
        row = self.freq_df[self.freq_df["Predicted Crop"] == crop_key]

        if row.empty:
            raise ValueError(f"No all-rule parameter frequency found for {crop_name}")

        return row.iloc[0]

    def get_rep_crop_frequency(self, crop_name):
        """
        Retrieve parameter frequency from the selected representative rules.
        """

        crop_key = crop_name.lower().strip()
        row = self.rep_freq_df[self.rep_freq_df["Predicted Crop"] == crop_key]

        if row.empty:
            raise ValueError(f"No representative-rule frequency found for {crop_name}")

        return row.iloc[0]

    def get_crop_ecocrop(self, crop_name):
        """
        Retrieve standardized FAO GAEZ Ecocrop information for the predicted crop.
        """

        crop_key = crop_name.lower().strip()
        row = self.ecocrop_df[self.ecocrop_df["crop"] == crop_key]

        if row.empty:
            raise ValueError(f"No FAO Ecocrop data found for {crop_name}")

        return row.iloc[0]

    # ============================================================
    # Explanation pipeline
    # ============================================================
    def generate_crop_explanation(self, crop_name, user_input):
        """
        Generate explanation components for one recommended crop.
        """

        freq_row = self.get_crop_frequency(crop_name)
        rep_freq_row = self.get_rep_crop_frequency(crop_name)
        eco = self.get_crop_ecocrop(crop_name)

        dominant_params_all = get_dominant_parameters(freq_row, min_params=3)
        dominant_params_rep = get_dominant_parameters(rep_freq_row, min_params=3)

        return {
            "crop": crop_name,
            "dominant_parameters_all_rules": dominant_params_all,
            "dominant_parameters_representative_rules": dominant_params_rep,
            "dominant_parameter_labels": [
                PARAMETER_LABELS[p] for p in dominant_params_rep.keys()
            ],
            "rule_interpretation": generate_rule_interpretation(
                crop_name,
                freq_row,
                dominant_params_all,
                dominant_params_rep,
            ),
            "ecocrop_comparison": generate_ecocrop_comparison(crop_name, eco),
            "agronomic_interpretation": generate_agronomic_interpretation(
                crop_name,
                eco,
                dominant_params_rep,
            ),
            "overall_interpretation": generate_overall_interpretation(
                crop_name,
                eco,
                dominant_params_rep,
            ),
            "input_fao_comparison": generate_input_fao_comparison(
                user_input,
                crop_name,
                eco,
            ),
        }

    def recommend(self, user_input, top_n=3):
        """
        Complete multi-crop recommendation pipeline:

        input
        → probability-based top 3 crop recommendation
        → rule evidence retrieval for each crop
        → FAO Ecocrop comparison for each crop
        → agronomic explanation for each crop
        """

        top_crops = self.predict_top_crops(user_input, top_n=top_n)

        recommendations = []

        for crop_item in top_crops:
            crop_name = crop_item["crop"]
            explanation = self.generate_crop_explanation(crop_name, user_input)
            image_path = find_crop_image(crop_name)

            recommendations.append({
                "rank": crop_item["rank"],
                "crop": crop_name,
                "probability": crop_item["probability"],
                "image_path": str(image_path) if image_path else None,
                "explanation": explanation,
            })

        return recommendations