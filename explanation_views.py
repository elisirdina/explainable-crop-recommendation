import streamlit as st

from ui_helpers import (
    get_confidence_label,
    get_rank_emoji,
    display_parameter_bars,
)

def display_detailed_explanations(recommendations):
    with st.container(border=True):
        st.markdown("### 💡 DETAILED EXPLANATION FOR EACH RECOMMENDED CROP")

        for item in recommendations:
            crop_name = item["crop"].title()
            explanation = item["explanation"]

            with st.container(border=True):
                col1, col2 = st.columns([1, 3])

                with col1:
                    if item["image_path"]:
                        st.image(item["image_path"], width=220)
                    else:
                        st.info("Crop image not found.")

                with col2:
                    confidence_label, stars = get_confidence_label(item["probability"])
                    st.subheader(f"{get_rank_emoji(item['rank'])} {crop_name}")
                    st.write(f"**Confidence:** {stars} {confidence_label}")
                    st.write(
                        "**Dominant explanatory parameters:** "
                        + ", ".join(explanation["dominant_parameter_labels"])
                    )

                with st.expander(f"📊 Rule evidence bars for {crop_name}", expanded=False):
                    col_a, col_b = st.columns(2)

                    with col_a:
                        display_parameter_bars(
                            explanation["dominant_parameters_all_rules"],
                            "Complete extracted rule set",
                        )

                    with col_b:
                        display_parameter_bars(
                            explanation["dominant_parameters_representative_rules"],
                            "Representative rule set",
                        )

                with st.expander(f"❓ Why was {crop_name} recommended?", expanded=False):
                    st.write(explanation["rule_interpretation"])

                with st.expander(f"🌍 Ecological evidence for {crop_name}", expanded=False):
                    st.write(explanation["ecocrop_comparison"])

                with st.expander(f"🌱 Agronomic interpretation for {crop_name}", expanded=False):
                    st.write(explanation["agronomic_interpretation"])

                with st.expander(f"🧠 Overall explanation for {crop_name}", expanded=False):
                    st.write(explanation["overall_interpretation"])

        st.info(
            "This recommendation supports preliminary crop suitability screening. Final planting "
            "decisions should also consider local soil testing, climate, crop variety, management "
            "practices, market demand, and expert agronomic advice."
        )
