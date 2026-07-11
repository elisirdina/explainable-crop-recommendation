import streamlit as st

def show_sidebar_status(user_input=None):
    """
    Display user-focused sidebar guidance for the prototype.

    The sidebar explains:
    1. What the prototype does
    2. How the user should use it
    3. How to interpret probability ranking
    4. How to interpret the explanation sections
    5. What limitations users should know
    """

    st.sidebar.markdown(
        """
        <div class="sidebar-title">
            🌾 SMART-CROP GUIDE
        </div>

        <div class="sidebar-section">
            <div class="sidebar-section-title">🔎 ABOUT THIS PROTOTYPE</div>
            <div class="sidebar-text">
                This prototype helps users identify suitable crop options based on soil
                and environmental conditions. It provides ranked crop recommendations
                together with explanation evidence to support decision-making.
            </div>
        </div>

        <div class="sidebar-section">
            <div class="sidebar-section-title">📝 HOW TO USE</div>
            <div class="sidebar-text">
                1. Enter the soil and environmental values.<br>
                2. Click <b>Recommend Crops</b>.<br>
                3. Review the top three recommended crops.<br>
                4. Read the decision-support summary.<br>
                5. Compare the input values with ecological references.<br>
                6. Open the detailed explanation sections for more evidence.
            </div>
        </div>

        <div class="sidebar-section">
            <div class="sidebar-section-title">📊 ABOUT PROBABILITY RANKING</div>
            <div class="sidebar-text">
                The crop ranked first is the crop most strongly matched with the input
                conditions. The second and third crops are shown as alternatives, not as
                equally suitable choices.
                <br><br>
                A higher probability means the system found stronger similarity between
                the input values and the learned crop patterns. Low-probability crops
                should be treated as weaker alternatives.
            </div>
        </div>

        <div class="sidebar-section">
            <div class="sidebar-section-title">💡 HOW TO READ THE EXPLANATION</div>
            <div class="sidebar-text">
                <b>Dominant parameters</b> show which input factors contributed most
                often in the selected rule evidence.<br><br>
                <b>Ecological match</b> shows whether the input values align with
                available crop ecology information.<br><br>
                <b>Agronomic interpretation</b> explains the recommendation using
                crop-growing knowledge and nutrient-related evidence.
            </div>
        </div>

        <div class="sidebar-section">
            <div class="sidebar-section-title">⚠️ WHAT USERS SHOULD KNOW</div>
            <div class="sidebar-text">
                This prototype supports preliminary crop suitability screening. It does
                not replace expert agronomic advice, field inspection, laboratory soil
                testing, local climate assessment, crop variety selection, or market
                consideration.
            </div>
        </div>

        <div class="sidebar-info-box">
            ⓘ Use the recommendation as decision-support evidence, not as a final
            planting prescription.
        </div>
        """,
        unsafe_allow_html=True,
    )
