import pandas as pd
import streamlit as st

from db import load_user_recommendation_history


def display_recommendation_history():
    with st.container(border=True):
        st.markdown("### 🕒 MY RECENT RECOMMENDATIONS")

        history = load_user_recommendation_history(limit=10)

        if not history:
            st.info("No recommendation history found yet.")
            return

        rows = []

        for item in history:
            rows.append(
                {
                    "Date": item["created_at"],
                    "Top Crop": item["top_crop"],
                    "Top Probability": round(float(item["top_probability"]), 4),
                }
            )

        history_df = pd.DataFrame(rows)

        st.dataframe(
            history_df,
            hide_index=True,
            use_container_width=True,
        )