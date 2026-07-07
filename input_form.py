import streamlit as st

def get_user_input():
    with st.container(border=True):
        st.markdown("### 📝 INPUT PARAMETERS")
        st.caption(
            "Input values are limited to the observed dataset range to avoid unsupported "
            "predictions outside the model's learned decision space."
        )

        col1, col2, col3, col4 = st.columns(4)

        with col1:
            n = st.number_input(
                "Nitrogen (N)",
                min_value=0.0,
                max_value=140.0,
                value=24.0,
                step=1.0,
                help="Dataset-supported range: 0–140",
            )
            humidity = st.number_input(
                "Humidity (%)",
                min_value=14.3,
                max_value=99.9,
                value=90.7,
                step=0.1,
                help="Dataset-supported range: 14.3–99.9%",
            )

        with col2:
            p = st.number_input(
                "Phosphorus (P)",
                min_value=5.0,
                max_value=145.0,
                value=128.0,
                step=1.0,
                help="Dataset-supported range: 5–145",
            )
            soil_moisture = st.number_input(
                "Soil Moisture (%)",
                min_value=10.0,
                max_value=29.9,
                value=26.1,
                step=0.1,
                help="Dataset-supported range: 10.0–29.9%",
            )

        with col3:
            k = st.number_input(
                "Potassium (K)",
                min_value=5.0,
                max_value=205.0,
                value=196.0,
                step=1.0,
                help="Dataset-supported range: 5–205",
            )
            ph = st.number_input(
                "Soil pH",
                min_value=3.5,
                max_value=9.9,
                value=5.5,
                step=0.1,
                help="Dataset-supported range: 3.5–9.9",
            )

        with col4:
            temperature = st.number_input(
                "Temperature (°C)",
                min_value=8.8,
                max_value=43.7,
                value=22.8,
                step=0.1,
                help="Dataset-supported range: 8.8–43.7°C",
            )

            recommend_button = st.button(
                "🌾 Recommend Crops",
                type="primary",
                use_container_width=True,
            )

    user_input = {
        "N": n,
        "P": p,
        "K": k,
        "temperature": temperature,
        "humidity": humidity,
        "soil_moisture": soil_moisture,
        "ph": ph,
    }

    return user_input, recommend_button
