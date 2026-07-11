import streamlit as st

def show_sidebar_status(user_input=None):
    """
    Display user-focused sidebar guidance for the prototype.

    The sidebar explains:
    1. What the prototype does
    2. How the prototype workflow works
    3. How to use the prototype
    4. How users should interpret probability ranking
    5. What th decision-support means
    6. How to interpret the explanation sections
    7. What limitations users should know
    """

    st.sidebar.markdown(
        """
        <div class="sidebar-title"><br>
            🌾 SMART-CROP GUIDE
        </div>

        <div class="sidebar-section">
            <div class="sidebar-section-title">🔎 ABOUT THIS PROTOTYPE</div>
            <div class="sidebar-text">
                SMART-CROP is an explainable crop recommendation prototype that helps users
                identify suitable crop options based on soil and environmental conditions.
                It provides ranked crop recommendations
                together with explanation evidence to support decision-making.
            </div>
        </div>

        <div class="sidebar-section">
            <div class="sidebar-section-title">⚙️ PROTOTYPE WORKFLOW</div>
            <div class="sidebar-text">
                <b>1. Input</b><br>
                Users enter soil and environmental values, including N, P, K,
                temperature, humidity, soil moisture, and soil pH.
                <br><br>

                <b>2. Random Forest prediction</b><br>
                The system analyses the input values and ranks the most suitable
                crop options based on learned crop patterns.
                <br><br>

                <b>3. Rule extraction</b><br>
                Extracted decision rules are used to identify which input parameters
                contributed to the recommendation.
                <br><br>

                <b>4. FAO Ecocrop comparison</b><br>
                The input values are compared with available FAO Ecocrop information
                to check ecological suitability.
                <br><br>

                <b>5. Explanation output</b><br>
                The prototype presents probability ranking, dominant parameters,
                ecological match, rule evidence, agronomic interpretation, and
                overall explanation.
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
            <div class="sidebar-section-title">🧭 DECISION SUPPORT SUMMARY</div>
            <div class="sidebar-text">
                The decision-support summary helps users understand the main
                recommendation in simple terms.
                <br><br>

                <b>Recommended action</b><br>
                This part identifies the strongest recommended crop based on the highest
                model confidence. It also explains whether the second and third ranked
                crops should be treated as possible alternatives or weak alternatives.
                <br><br>

                <b>Why not the other crops?</b><br>
                This part compares the top-ranked crop with the lower-ranked crops using
                their probability differences. It helps users understand why the first
                crop was selected as the strongest recommendation and why the other crops
                were ranked lower.
                <br><br>

                The summary supports decision-making by clarifying which crop should be
                prioritized, but the final planting decision should still consider local
                field conditions and expert advice.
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
