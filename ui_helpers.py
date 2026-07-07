import base64
import html
from pathlib import Path

import streamlit as st

def get_confidence_label(probability):
    """
    Convert probability score into a user-friendly confidence level.
    """

    if probability >= 0.80:
        return "Very High Confidence", "★★★★★"

    if probability >= 0.60:
        return "High Confidence", "★★★★☆"

    if probability >= 0.40:
        return "Moderate Confidence", "★★★☆☆"

    if probability >= 0.20:
        return "Low Confidence", "★★☆☆☆"

    return "Very Low Confidence", "★☆☆☆☆"

def get_rank_emoji(rank):
    """
    Return rank emoji for top 3 crop recommendations.
    """

    if rank == 1:
        return "🥇"

    if rank == 2:
        return "🥈"

    if rank == 3:
        return "🥉"

    return f"{rank}."

def get_recommendation_role(rank, probability):
    """
    Convert rank and probability into a simple user-facing role label.
    """

    if rank == 1 and probability >= 0.60:
        return "Strong recommendation", "role-strong"

    if rank == 1:
        return "Primary recommendation", "role-primary"

    if probability >= 0.40:
        return "Viable alternative", "role-viable"

    if probability >= 0.20:
        return "Alternative option", "role-alternative"

    return "Weak alternative", "role-weak"

def image_to_base64(image_path):
    """
    Convert a local image file into base64 so it can be displayed
    inside a controlled HTML image frame.
    """

    if not image_path:
        return None

    path = Path(image_path)

    if not path.exists():
        return None

    suffix = path.suffix.lower()

    if suffix in [".jpg", ".jpeg"]:
        mime_type = "image/jpeg"
    elif suffix == ".png":
        mime_type = "image/png"
    elif suffix == ".webp":
        mime_type = "image/webp"
    else:
        return None

    with open(path, "rb") as image_file:
        encoded = base64.b64encode(image_file.read()).decode("utf-8")

    return f"data:{mime_type};base64,{encoded}"

def render_fixed_table(df, column_widths=None, table_extra_class=""):
    """
    Render a non-adjustable HTML table with fixed column widths,
    centered values, equal row heights, and wrapped long text.
    """

    if column_widths is None:
        column_widths = ["20%"] * len(df.columns)

    colgroup = "".join(
        f'<col style="width: {width};">'
        for width in column_widths
    )

    header_html = "".join(
        f'<th><div class="fixed-table-cell"><span>{html.escape(str(column))}</span></div></th>'
        for column in df.columns
    )

    rows_html = ""

    for _, row in df.iterrows():
        cells_html = "".join(
            f'<td><div class="fixed-table-cell"><span>{html.escape(str(value))}</span></div></td>'
            for value in row
        )

        rows_html += f"<tr>{cells_html}</tr>"

    table_html = (
        '<div class="fixed-table-wrapper">'
        f'<table class="fixed-table {table_extra_class}">'
        f'<colgroup>{colgroup}</colgroup>'
        f'<thead><tr>{header_html}</tr></thead>'
        f'<tbody>{rows_html}</tbody>'
        '</table>'
        '</div>'
    )

    st.html(table_html)

def keep_status_emoji_only(status_value):
    """
    Keep only the status emoji for the FAO comparison table.
    """

    status_text = str(status_value).strip()

    if status_text.startswith("✅"):
        return "✅"

    if status_text.startswith("⚠️"):
        return "⚠️"

    if status_text.startswith("❌"):
        return "❌"

    if status_text.startswith("ℹ️"):
        return "ℹ️"

    return status_text

def summarize_fao_match_emoji(comparison_rows):
    """
    Return only one emoji for the ecological match snapshot.

    The emoji summarizes the directly comparable FAO Ecocrop checks:
    ✅ = all directly comparable values are suitable
    ⚠️ = at least one value is slightly outside optimum
    ❌ = at least one value is outside optimum
    ℹ️ = mostly reference-only or not directly comparable data
    """

    suitable_count = sum("✅" in row["Status"] for row in comparison_rows)
    caution_count = sum("⚠️" in row["Status"] for row in comparison_rows)
    outside_count = sum("❌" in row["Status"] for row in comparison_rows)

    comparable_count = suitable_count + caution_count + outside_count

    if comparable_count == 0:
        return "ℹ️"

    if outside_count > 0:
        return "❌"

    if caution_count > 0:
        return "⚠️"

    return "✅"

def display_parameter_bars(parameter_dict, title):
    """
    Display dominant parameter frequencies as styled horizontal bars.
    This version includes local CSS so it does not depend on styles.py.
    """

    st.markdown(f"**{title}**")

    if not parameter_dict:
        st.info("No parameter frequency available.")
        return

    # Sort values from highest to lowest for better presentation
    sorted_items = sorted(
        parameter_dict.items(),
        key=lambda item: item[1],
        reverse=True,
    )

    max_value = max(parameter_dict.values())

    rows_html = ""

    for parameter, value in sorted_items:
        label = parameter.replace("_", " ").title()
        bar_width = (value / max_value) * 100 if max_value > 0 else 0

        rows_html += (
            '<div class="rule-bar-row">'
            '<div class="rule-bar-header">'
            f'<span class="rule-bar-label">{label}</span>'
            f'<span class="rule-bar-value">{value}</span>'
            '</div>'
            '<div class="rule-bar-track">'
            f'<div class="rule-bar-fill" style="width: {bar_width}%;"></div>'
            '</div>'
            '</div>'
        )

    chart_html = (
        '<style>'
        '.rule-bar-wrapper { margin-top: 0.75rem; }'
        '.rule-bar-row { margin-bottom: 1rem; }'
        '.rule-bar-header { '
        'display: flex; justify-content: space-between; align-items: center; '
        'margin-bottom: 0.35rem; }'
        '.rule-bar-label { '
        'font-weight: 700; color: #1f2937; font-size: 0.95rem; }'
        '.rule-bar-value { '
        'font-weight: 800; color: #0b3d2e; font-size: 0.9rem; '
        'background-color: #eef7f1; border: 1px solid #d8ead6; '
        'border-radius: 8px; padding: 0.12rem 0.55rem; min-width: 34px; '
        'text-align: center; }'
        '.rule-bar-track { '
        'width: 100%; height: 13px; background-color: #e5e7eb; '
        'border-radius: 999px; overflow: hidden; }'
        '.rule-bar-fill { '
        'height: 100%; background: linear-gradient(90deg, #2e8b57, #0b6b45); '
        'border-radius: 999px; }'
        '</style>'
        f'<div class="rule-bar-wrapper">{rows_html}</div>'
    )

    st.html(chart_html)

def summarize_fao_match(comparison_rows):
    suitable_count = sum("✅" in row["Status"] for row in comparison_rows)
    caution_count = sum("⚠️" in row["Status"] for row in comparison_rows)
    outside_count = sum("❌" in row["Status"] for row in comparison_rows)

    if outside_count > 0:
        return f"{outside_count} outside optimum; {suitable_count} suitable"

    if caution_count > 0:
        return f"{caution_count} slightly outside; {suitable_count} suitable"

    if suitable_count > 0:
        return f"{suitable_count} suitable values"

    return "Reference-based comparison available"

def build_decision_support_text(recommendations):
    """
    Build a concise decision message that explains which crop is strongest
    and how weaker alternatives should be interpreted.
    """

    if not recommendations:
        return "No recommendation was generated."

    top_crop = recommendations[0]["crop"].title()
    top_probability = recommendations[0]["probability"]
    top_confidence, _ = get_confidence_label(top_probability)

    alternatives = recommendations[1:]

    if not alternatives:
        return (
            f"{top_crop} is the strongest recommendation because it has the highest model "
            f"confidence ({top_confidence})."
        )

    weak_alternatives = [
        item["crop"].title()
        for item in alternatives
        if item["probability"] < 0.20
    ]

    alternative_names = ", ".join(item["crop"].title() for item in alternatives)

    if len(weak_alternatives) == len(alternatives):
        return (
            f"{top_crop} is the strongest recommendation because it has the highest model "
            f"confidence ({top_confidence}). {alternative_names} were also considered by the model, "
            f"but their confidence scores are much lower, so they should be treated as weak alternatives "
            f"rather than equally suitable crops."
        )

    return (
        f"{top_crop} is the strongest recommendation because it has the highest model "
        f"confidence ({top_confidence}). {alternative_names} were also considered by the model and "
        f"should be reviewed as lower-ranked alternatives rather than final selections."
    )

def build_why_not_other_crops_text(recommendations):
    """
    Build a concise contrast between the first-ranked crop and the other top crops.
    """

    if len(recommendations) < 2:
        return ""

    top_crop = recommendations[0]["crop"].title()
    top_probability = recommendations[0]["probability"]

    contrast_parts = []

    for item in recommendations[1:]:
        crop_name = item["crop"].title()
        probability = item["probability"]
        probability_gap = top_probability - probability

        contrast_parts.append(
            f"{crop_name} was ranked lower because its model probability was "
            f"{probability:.4f}, which is {probability_gap:.4f} lower than {top_crop}."
        )

    return (
        f"{top_crop} had the highest model confidence because the input conditions most closely "
        f"matched the learned crop patterns for {top_crop}. "
        + " ".join(contrast_parts)
    )
