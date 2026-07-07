import pandas as pd
import streamlit as st

from ui_helpers import (
    get_confidence_label,
    get_rank_emoji,
    get_recommendation_role,
    image_to_base64,
    render_fixed_table,
    summarize_fao_match_emoji,
    keep_status_emoji_only,
    build_decision_support_text,
    build_why_not_other_crops_text,
)

def display_recommendation_cards(recommendations):
    card_blocks = ""

    for item in recommendations:
        crop_name = item["crop"].title()
        probability = item["probability"]
        confidence_label, stars = get_confidence_label(probability)
        role_label, role_class = get_recommendation_role(item["rank"], probability)
        image_src = image_to_base64(item["image_path"])

        if image_src:
            image_html = (
                '<div class="top-crop-image-frame">'
                f'<img src="{image_src}" class="top-crop-image">'
                '</div>'
            )
        else:
            image_html = (
                '<div class="missing-image-box">'
                'Crop image not found'
                '</div>'
            )

        card_blocks += (
            '<div class="top-crop-card">'
            '<div class="top-crop-title">'
            f'<span class="rank-emoji">{get_rank_emoji(item["rank"])}</span>'
            f'{crop_name}'
            '</div>'
            f'<div class="recommendation-role {role_class}">{role_label}</div>'
            f'{image_html}'
            f'<div class="top-crop-stars">{stars}</div>'
            f'<div class="top-crop-confidence">{confidence_label}</div>'
            '</div>'
        )

    section_html = (
        '<div class="top-rec-section">'
        '<h3>🏆 TOP 3 CROP RECOMMENDATIONS</h3>'
        '<div class="top-crop-grid">'
        f'{card_blocks}'
        '</div>'
        '</div>'
    )

    st.markdown(section_html, unsafe_allow_html=True)

def display_decision_support_summary(recommendations):
    """
    Display a user-facing decision message after the top 3 recommendations.
    """

    decision_text = build_decision_support_text(recommendations)
    contrast_text = build_why_not_other_crops_text(recommendations)

    st.markdown(
        (
            '<div class="decision-summary-card">'
            '<h3>🧭 DECISION SUPPORT SUMMARY</h3>'
            f'<p><b>Recommended action:</b> {decision_text}</p>'
            f'<p><b>Why not the other crops?</b> {contrast_text}</p>'
            '</div>'
        ),
        unsafe_allow_html=True,
    )

def display_recommendation_summary(recommendations):
    with st.container(border=True):
        st.markdown("### 📋 RECOMMENDATION SUMMARY")

        rows = []

        for item in recommendations:
            crop_name = item["crop"].title()
            probability = item["probability"]
            explanation = item["explanation"]

            confidence_label, stars = get_confidence_label(probability)
            role_label, _ = get_recommendation_role(item["rank"], probability)

            rows.append({
                "Rank": get_rank_emoji(item["rank"]),
                "Crop": crop_name,
                "Decision Role": role_label,
                "Confidence": f"{stars} {confidence_label}",
                "Dominant Parameters": ", ".join(explanation["dominant_parameter_labels"]),
                "Ecological Match": summarize_fao_match_emoji(
                    explanation["input_fao_comparison"]
                ),
            })

        summary_df = pd.DataFrame(rows)

        render_fixed_table(
            summary_df,
            column_widths=["8%", "14%", "18%", "20%", "24%", "16%"],
        )
        
        st.caption(
            "✅ Good ecological match | ⚠️ Partial ecological match | "
            "❌ Weak ecological match | ℹ️ Limited FAO comparison"
        )

        with st.expander("Probability ranking"):
            st.info(
                "A higher probability means the model found the crop more similar to the learned "
                "crop patterns in the training dataset. Low-probability crops are shown only as "
                "alternatives, not as equally suitable recommendations."
            )

            probability_rows = []

            for item in recommendations:
                confidence_label, _ = get_confidence_label(item["probability"])
                probability_rows.append({
                    "Rank": get_rank_emoji(item["rank"]),
                    "Crop": item["crop"].title(),
                    "Probability Score": round(item["probability"], 4),
                    "Interpretation": confidence_label,
                })

            probability_df = pd.DataFrame(probability_rows)

            render_fixed_table(
                probability_df,
                column_widths=["15%", "30%", "25%", "30%"],
            )

def display_input_fao_comparison(recommendations):
    with st.container(border=True):
        st.markdown("### 📊 INPUT VS FAO ECOCROP COMPARISON")

        st.caption(
            "Compares the input values with the available FAO Ecocrop information "
            "for each recommended crop. N, P, K and soil moisture are interpreted cautiously because "
            "Ecocrop does not provide direct crop-specific thresholds for all parameters."
        )

        tabs = st.tabs([item["crop"].title() for item in recommendations])

        for tab, item in zip(tabs, recommendations):
            with tab:
                comparison_df = pd.DataFrame(
                    item["explanation"]["input_fao_comparison"]
                )

                comparison_df["Status"] = comparison_df["Status"].apply(
                    keep_status_emoji_only
                )

                render_fixed_table(
                    comparison_df,
                    column_widths=["16%", "12%", "30%", "12%", "30%"],
                    table_extra_class="fixed-table-tall",
                )

                st.caption(
                    "✅ Suitable | ⚠️ Slightly outside optimum | ❌ Outside optimum | "
                    "ℹ️ Reference only or not specified"
                )

        st.info(
            "Ecocrop provides ecological requirements based on global crop information. "
            "Local field conditions and agronomic judgment should also be considered."
        )
