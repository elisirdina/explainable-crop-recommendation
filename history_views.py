import pandas as pd
import streamlit as st

from db import load_user_recommendation_history
from ui_helpers import render_fixed_table


TIMEZONE_OPTIONS = {
    "Malaysia / Kuala Lumpur": "Asia/Kuala_Lumpur",
    "Singapore": "Asia/Singapore",
    "Indonesia / Jakarta": "Asia/Jakarta",
    "Thailand / Bangkok": "Asia/Bangkok",
    "UTC": "UTC",
    "United Kingdom / London": "Europe/London",
    "United States / New York": "America/New_York",
}


def format_time_by_timezone(timestamp_value, timezone_name):
    """
    Convert Supabase UTC timestamp into the selected user timezone.
    """

    timestamp = pd.to_datetime(timestamp_value, utc=True)
    local_time = timestamp.tz_convert(timezone_name)

    return local_time.strftime("%d/%m/%Y %I:%M %p")


def display_recommendation_history():
    """
    Display recent saved recommendation history for the logged-in user.
    """

    st.markdown("### 🕒 MY RECENT RECOMMENDATIONS")

    selected_timezone_label = st.selectbox(
        "Display time zone",
        options=list(TIMEZONE_OPTIONS.keys()),
        index=0,
    )

    selected_timezone = TIMEZONE_OPTIONS[selected_timezone_label]

    history = load_user_recommendation_history(limit=10)

    if not history:
        st.info("No recommendation history found yet.")
        return

    rows = []

    for item in history:
        rows.append({
            "Date and Time": format_time_by_timezone(
                item["created_at"],
                selected_timezone,
            ),
            "Top Crop": item["top_crop"],
            "Top Probability": round(float(item["top_probability"]), 4),
        })

    history_df = pd.DataFrame(rows)

    render_fixed_table(
        history_df,
        column_widths=["40%", "35%", "25%"],
    )

    st.caption(
        f"Time is displayed using the selected timezone: {selected_timezone_label}."
    )
