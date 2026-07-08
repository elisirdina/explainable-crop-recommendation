import traceback

from history_views import display_recommendation_history
import streamlit as st

from recommender import ExplainableCropRecommender
from styles import apply_custom_css
from sidebar import show_sidebar_status
from input_form import get_user_input
from recommendation_views import (
    display_recommendation_cards,
    display_decision_support_summary,
    display_recommendation_summary,
    display_input_fao_comparison,
)
from history_views import display_recommendation_history
from explanation_views import (display_detailed_explanations)
from auth import show_auth_page, show_logged_in_sidebar
from db import save_recommendation_history

# ============================================================
# Streamlit page configuration
# ============================================================
st.set_page_config(
    page_title="Explainable Crop Recommendation Prototype",
    page_icon="🌾",
    layout="wide",
)

# ============================================================
# Cached recommender
# ============================================================
@st.cache_resource
def load_recommender():
    return ExplainableCropRecommender()

# ============================================================
# Workflow
# ============================================================
def display_workflow():
    st.markdown(
        """
        <div class="workflow-card">
            <h4>⚙️ PROTOTYPE WORKFLOW</h4>
            <div class="workflow-row">
                <div class="workflow-item">
                    <div class="workflow-icon">🌿</div>
                    <b>Input</b><br>Parameters
                </div>
                <div class="workflow-arrow">→</div>
                <div class="workflow-item">
                    <div class="workflow-icon">🧠</div>
                    <b>Random Forest</b><br>Prediction
                </div>
                <div class="workflow-arrow">→</div>
                <div class="workflow-item">
                    <div class="workflow-icon">📝</div>
                    <b>Rule Extraction</b><br>Representative Rules
                </div>
                <div class="workflow-arrow">→</div>
                <div class="workflow-item">
                    <div class="workflow-icon">🌍</div>
                    <b>FAO Ecocrop</b><br>Physiology
                </div>
                <div class="workflow-arrow">→</div>
                <div class="workflow-item">
                    <div class="workflow-icon">✅</div>
                    <b>Explainable</b><br>Recommendations
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

# ============================================================
# Main app
# ============================================================
def main():
    apply_custom_css()

    if not show_auth_page():
        return

    show_logged_in_sidebar()

    st.title("🌾 Explainable Crop Recommendation Prototype")
    st.caption("Random Forest prediction with rule evidence and agronomic interpretation")

    display_workflow()

    user_input, recommend_button = get_user_input()

    show_sidebar_status(user_input)

    with st.expander("🕒 View my recommendation history", expanded=False):
        display_recommendation_history()

    if recommend_button:
        try:
            recommender = load_recommender()
            recommendations = recommender.recommend(user_input, top_n=3)

            display_recommendation_cards(recommendations)
            display_decision_support_summary(recommendations)
            display_recommendation_summary(recommendations)
            display_input_fao_comparison(recommendations)
            display_detailed_explanations(recommendations)

            try:
                save_recommendation_history(user_input, recommendations)
                st.success("Recommendation history saved to your account.")
            except Exception as save_error:
                st.warning("Recommendation was generated, but the history could not be saved.")
                st.caption(str(save_error))

        except Exception as error:
            st.error("The prototype could not generate crop recommendations.")
            st.exception(error)

            with st.expander("Technical traceback"):
                st.code(traceback.format_exc())
                
if __name__ == "__main__":
    main()
