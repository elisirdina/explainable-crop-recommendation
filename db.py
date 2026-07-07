import streamlit as st
from supabase import create_client

from ui_helpers import (
    get_confidence_label,
    summarize_fao_match_emoji,
)


def get_supabase_client():
    """
    Create a Supabase client.

    This function is not cached because each user session may have
    different authentication tokens.
    """

    url = st.secrets["supabase"]["url"]
    anon_key = st.secrets["supabase"]["anon_key"]

    return create_client(url, anon_key)


def get_authenticated_supabase_client():
    """
    Create a Supabase client using the current user's access token.
    This allows Row Level Security policies to recognize auth.uid().
    """

    supabase = get_supabase_client()

    access_token = st.session_state.get("access_token")
    refresh_token = st.session_state.get("refresh_token")

    if access_token and refresh_token:
        supabase.auth.set_session(access_token, refresh_token)

    return supabase


def build_result_records(recommendations):
    """
    Convert recommendation output into JSON-serializable records.
    """

    result_records = []

    for item in recommendations:
        confidence_label, stars = get_confidence_label(item["probability"])

        result_records.append(
            {
                "rank": int(item["rank"]),
                "crop": item["crop"].title(),
                "probability": float(item["probability"]),
                "confidence_label": confidence_label,
                "stars": stars,
                "dominant_parameters": item["explanation"]["dominant_parameter_labels"],
                "ecological_match": summarize_fao_match_emoji(
                    item["explanation"]["input_fao_comparison"]
                ),
            }
        )

    return result_records


def save_recommendation_history(user_input, recommendations):
    """
    Save one recommendation session into Supabase.
    """

    if not st.session_state.get("authenticated"):
        return None

    supabase = get_authenticated_supabase_client()

    top_item = recommendations[0]
    result_records = build_result_records(recommendations)

    record = {
        "user_id": st.session_state.user_id,
        "input_values": {
            "N": float(user_input["N"]),
            "P": float(user_input["P"]),
            "K": float(user_input["K"]),
            "temperature": float(user_input["temperature"]),
            "humidity": float(user_input["humidity"]),
            "soil_moisture": float(user_input["soil_moisture"]),
            "ph": float(user_input["ph"]),
        },
        "results": result_records,
        "top_crop": top_item["crop"].title(),
        "top_probability": float(top_item["probability"]),
    }

    response = (
        supabase
        .table("recommendation_history")
        .insert(record)
        .execute()
    )

    return response


def load_user_recommendation_history(limit=10):
    """
    Load recent recommendation history for the logged-in user.
    """

    if not st.session_state.get("authenticated"):
        return []

    supabase = get_authenticated_supabase_client()

    response = (
        supabase
        .table("recommendation_history")
        .select("*")
        .order("created_at", desc=True)
        .limit(limit)
        .execute()
    )

    return response.data