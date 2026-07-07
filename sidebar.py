import streamlit as st

from data_loader import check_required_files

def show_sidebar_status(user_input=None):
    file_status = check_required_files()

    def check_icon(exists):
        return "✅" if exists else "❌"

    rf_status = check_icon(file_status.get("RF model", False))
    scaler_status = check_icon(file_status.get("Scaler", False))
    encoder_status = check_icon(file_status.get("Label encoder", False))
    all_rule_status = check_icon(file_status.get("All-rule frequency", False))
    rep_rule_status = check_icon(file_status.get("Representative-rule frequency", False))
    fao_status = check_icon(file_status.get("FAO Ecocrop reference", False))

    st.sidebar.markdown(
        f"""
        <div class="sidebar-title">
            🗂️ RESOURCES
        </div>

        <div class="sidebar-check-row">{rf_status}<span>RF model</span></div>
        <div class="sidebar-check-row">{scaler_status}<span>Scaler</span></div>
        <div class="sidebar-check-row">{encoder_status}<span>Label encoder</span></div>
        <div class="sidebar-check-row">{all_rule_status}<span>All-rule frequency</span></div>
        <div class="sidebar-check-row">{rep_rule_status}<span>Representative-rule frequency</span></div>
        <div class="sidebar-check-row">{fao_status}<span>FAO Ecocrop reference</span></div>

        <div class="sidebar-section">
            <div class="sidebar-section-title">🔎 ABOUT</div>
            <div class="sidebar-text">
                This prototype recommends crops based on soil and environmental conditions
                using an optimized Random Forest model, rule evidence, and agronomic
                interpretation with FAO Ecocrop data.
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if user_input:
        st.sidebar.markdown(
            f"""
            <div class="sidebar-section">
                <div class="sidebar-model-card">
                    <div class="sidebar-model-title">📈 Model Information</div>
                    <div class="sidebar-model-row"><span>Model</span><span>Random Forest</span></div>
                    <div class="sidebar-model-row"><span>Confidence type</span><span>Probability</span></div>
                    <div class="sidebar-model-row"><span>Data source</span><span>Smart Farming 2024</span></div>
                </div>

            <div class="sidebar-info-box">
                ⓘ Probability scores indicate the likelihood of each crop being the most suitable
                based on the input conditions.
            </div>
            """,
            unsafe_allow_html=True,
        )