import pandas as pd
import re

FEATURE_NAMES = ["N", "P", "K", "temperature", "humidity", "soil_moisture", "ph"]

PARAMETER_LABELS = {
    "N": "nitrogen",
    "P": "phosphorus",
    "K": "potassium",
    "temperature": "temperature",
    "humidity": "humidity",
    "soil_moisture": "soil moisture",
    "ph": "soil pH",
}

ENVIRONMENTAL_PARAMS = ["temperature", "humidity"]
SOIL_PARAMS = ["soil_moisture", "ph"]
NUTRIENT_PARAMS = ["N", "P", "K"]

NPK_PHYSIOLOGY = {
    "N": (
        "Nitrogen is associated with chlorophyll formation, vegetative growth, "
        "amino acid synthesis, protein production, and leaf development."
    ),
    "P": (
        "Phosphorus is involved in ATP production, nucleic acid synthesis, "
        "phospholipid formation, root development, and energy transfer within plant cells."
    ),
    "K": (
        "Potassium contributes to enzyme activation, protein synthesis, photosynthesis, "
        "sugar transport, water regulation, and stress tolerance."
    ),
}

# ============================================================
# Missing value handling functions
# ============================================================
def is_not_specified(value):
    """
    Check whether a standardized Ecocrop value is missing or not specified.
    """

    if pd.isna(value):
        return True

    value = str(value).strip().lower()

    # Exact missing values
    if value == "":
        return True

    # Missing phrases
    missing_patterns = [
        "not specified",
        "nan",
        "none",
        "no specified",
        "has no specified",
        "no specific",
        "not provided",
        "not available",
        "preference not specified",
        "information not specified",
        "requirement not specified",
    ]

    return any(pattern in value for pattern in missing_patterns)

def safe_value(value):
    """
    Return None if the value is missing/not specified.
    Otherwise return cleaned string.
    """
    
    if is_not_specified(value):
        return None
    
    return str(value).strip()

# ============================================================
# Text formatting functions
# ============================================================
def format_param_list(params):
    """
    Convert parameter keys into readable parameter names.
    """
    
    labels = [PARAMETER_LABELS[p] for p in params]

    if len(labels) == 0:
        return ""

    if len(labels) == 1:
        return labels[0]

    if len(labels) == 2:
        return f"{labels[0]} and {labels[1]}"

    return ", ".join(labels[:-1]) + f", and {labels[-1]}"

# ============================================================
# Dominant parameter selection with tie handling
# ============================================================
def get_dominant_parameters(freq_row, min_params=3):
    """
    Select dominant parameters without splitting tied frequencies.

    The function ranks parameters by frequency and keeps adding frequency tiers
    until at least min_params parameters are included.

    Example:
    P = 25
    humidity = 24
    N = 21
    K = 21
    temperature = 21
    ph = 21

    Result:
    P, humidity, N, K, temperature, ph

    This avoids arbitrarily excluding tied parameters.
    """
    
    param_freq = freq_row[FEATURE_NAMES].astype(int)
    sorted_freq = param_freq.sort_values(ascending=False)

    selected_params = {}
    selected_count = 0

    unique_frequencies = sorted_freq.drop_duplicates().tolist()

    for frequency in unique_frequencies:
        tied_params = sorted_freq[sorted_freq == frequency]

        for param, value in tied_params.items():
            selected_params[param] = int(value)

        selected_count += len(tied_params)

        if selected_count >= min_params:
            break

    return selected_params

# ============================================================
# Rule-set comparison functions
# ============================================================
def compare_dominant_parameters(dominant_params_all, dominant_params_rep):
    """
    Compare dominant parameters from:
    1. Complete extracted rule set
    2. Selected representative rules

    Returns:
    - consistent: same dominant parameter set
    - partial: some overlap
    - shifted: no overlap
    """
    
    all_set = set(dominant_params_all.keys())
    rep_set = set(dominant_params_rep.keys())
    overlap = all_set.intersection(rep_set)

    if all_set == rep_set:
        return "consistent", overlap

    if len(overlap) > 0:
        return "partial", overlap

    return "shifted", overlap

def generate_rep_comparison_sentence(dominant_params_all, dominant_params_rep):
    """
    Generate sentence comparing complete-rule dominant parameters and
    representative-rule dominant parameters.
    """
    
    relation, overlap = compare_dominant_parameters(
        dominant_params_all,
        dominant_params_rep,
    )

    rep_text = format_param_list(list(dominant_params_rep.keys()))

    if relation == "consistent":
        return (
            f"A consistent pattern was observed in the selected representative rules, "
            f"where {rep_text} were also retained as dominant parameters."
        )

    if relation == "partial":
        overlap_text = format_param_list(list(overlap))

        return (
            f"Partial overlap was observed in the selected representative rules, "
            f"where {rep_text} were most frequent. Among these, {overlap_text} also "
            f"appeared among the dominant parameters in the complete extracted rule set."
        )

    return (
        f"After representative rule selection, the dominant parameters shifted to "
        f"{rep_text}. This indicates that representative rule selection retained "
        f"parameters associated with higher-ranked rules rather than simply preserving "
        f"the most frequent parameters from the complete extracted rule set."
    )

# ============================================================
# Rule interpretation
# ============================================================
def generate_rule_interpretation(
    crop_name,
    freq_row,
    dominant_params_all,
    dominant_params_rep,
):
    """
    Generate model-based rule interpretation.

    The complete extracted rules are used to describe the broad model pattern.
    The representative-rule parameters are used as the final explanation basis.
    """
    
    total_rules = int(freq_row["Rule Count"]) if "Rule Count" in freq_row else int(freq_row["Total Rules"])

    all_text = format_param_list(list(dominant_params_all.keys()))
    rep_text = format_param_list(list(dominant_params_rep.keys()))

    rep_sentence = generate_rep_comparison_sentence(
        dominant_params_all,
        dominant_params_rep,
    )

    return (
        f"Among the {total_rules} extracted rules for {crop_name}, "
        f"{all_text} were identified as the dominant parameters in the complete extracted rule set. "
        f"{rep_sentence} Therefore, {rep_text} were used as the dominant explanatory parameters "
        f"for {crop_name} recommendation because they were retained in the selected representative "
        f"rules after rule quality assessment. This indicates that the explanation is based on "
        f"higher-ranked decision rules rather than frequency alone."
    )

# ============================================================
# Ecocrop comparison paragraph
# ============================================================
def generate_ecocrop_comparison(crop_name, eco):
    """
    Generate general Ecocrop comparison paragraph.
    Missing values are omitted instead of forced into the explanation.
    """
    
    sentences = []

    temperature = safe_value(eco["optimal_temperature"])
    rainfall = safe_value(eco["optimal_rainfall"])
    soil_ph = safe_value(eco["soil_pH"])
    fertility = safe_value(eco["soil_fertility"])

    if temperature and rainfall:
        sentences.append(
            f"Ecocrop describes that {crop_name} grows optimally at a temperature of "
            f"{temperature}°C and requires annual rainfall of {rainfall} mm."
        )

    drainage = safe_value(eco["drainage_summary"])
    if drainage:
        sentences.append(f"Ecocrop indicates that {crop_name} {drainage}.")

    if soil_ph and fertility:
        sentences.append(
            f"The crop prefers soil pH of {soil_ph} under {fertility} soil fertility conditions."
        )

    climate = safe_value(eco["climate_domain"])
    if climate:
        sentences.append(f"Ecocrop classifies {crop_name} within {climate}.")

    humidity = safe_value(eco["humidity_summary"])
    if humidity:
        sentences.append(f"Humidity information indicates that {crop_name} {humidity}.")

    light = safe_value(eco["light_summary"])
    if light:
        sentences.append(f"The crop also {light}.")

    return " ".join(sentences)

# ============================================================
# Agronomic interpretation
# ============================================================
def interpret_missing_ecocrop_param(param, crop_name):
    """
    Generate cautious wording when a dominant parameter is not specified in Ecocrop.
    """

    if param == "humidity":
        return (
            f"Humidity appeared among the dominant parameters for {crop_name}, indicating "
            f"that atmospheric moisture contributed to crop discrimination within the "
            f"Random Forest model. However, Ecocrop does not provide specific humidity "
            f"information for {crop_name}. Therefore, this finding is interpreted as "
            f"model-derived evidence rather than as a direct Ecocrop-supported humidity "
            f"requirement."
        )

    if param == "soil_moisture":
        return (
            f"Soil moisture appeared among the dominant parameters for {crop_name}, "
            f"indicating that water availability contributed to crop discrimination within "
            f"the Random Forest model. However, Ecocrop does not provide complete water-related "
            f"support through rainfall and drainage information for {crop_name}. Therefore, "
            f"this finding is interpreted cautiously as model-derived evidence rather than "
            f"as a direct Ecocrop-supported water requirement."
        )

    if param == "temperature":
        return (
            f"Temperature appeared among the dominant parameters for {crop_name}, indicating "
            f"that thermal conditions contributed to crop discrimination within the Random "
            f"Forest model. However, Ecocrop does not provide specific temperature information "
            f"for {crop_name}. Therefore, this finding is interpreted cautiously as "
            f"model-derived evidence rather than as a direct Ecocrop-supported temperature "
            f"requirement."
        )

    if param == "ph":
        return (
            f"Soil pH appeared among the dominant parameters for {crop_name}, indicating "
            f"that soil reaction contributed to crop discrimination within the Random Forest "
            f"model. However, Ecocrop does not provide specific soil pH information for "
            f"{crop_name}. Therefore, this finding is interpreted cautiously as model-derived "
            f"evidence rather than as a direct Ecocrop-supported soil pH requirement."
        )

    return ""

def interpret_npk_parameter(param, crop_name):
    """
    Interpret nitrogen, phosphorus, and potassium using general plant physiology.
    """
    
    label = PARAMETER_LABELS[param]

    return (
        f"{label.capitalize()} appeared among the dominant parameters for {crop_name}, indicating "
        f"that {label}-related variation contributed to crop discrimination. Since Ecocrop does not "
        f"provide crop-specific {label} requirements, nutrient-related rule conditions were interpreted "
        f"using general plant nutrient physiology. {NPK_PHYSIOLOGY[param]} Therefore, the repeated "
        f"occurrence of {label} is biologically plausible, but the extracted thresholds should be "
        f"understood as Random Forest decision boundaries rather than fertilizer prescriptions."
    )

def interpret_parameter(param, crop_name, eco):
    """
    Generate parameter-specific agronomic interpretation.
    """
    
    if param in NUTRIENT_PARAMS:
        return interpret_npk_parameter(param, crop_name)

    if param == "temperature":
        temp = safe_value(eco["optimal_temperature"])
        if temp:
            return (
                f"The frequent occurrence of temperature is consistent with Ecocrop, which reports "
                f"an optimum temperature range of {temp}°C for {crop_name}. This suggests that "
                f"thermal conditions contributed to the model's discrimination of {crop_name} suitability."
            )
        return interpret_missing_ecocrop_param(param, crop_name)

    if param == "humidity":
        humidity = safe_value(eco["humidity_summary"])
        if humidity:
            return (
                f"The prominence of humidity is consistent with Ecocrop, which indicates that "
                f"{crop_name} {humidity}. This suggests that atmospheric moisture conditions were "
                f"important in distinguishing {crop_name}."
            )
        return interpret_missing_ecocrop_param(param, crop_name)

    if param == "soil_moisture":
        rainfall = safe_value(eco["optimal_rainfall"])
        drainage = safe_value(eco["drainage_summary"])
        if rainfall and drainage:
            return (
                f"The repeated occurrence of soil moisture suggests that water availability contributed "
                f"to the recommendation of {crop_name}. This is supported by Ecocrop information on "
                f"annual rainfall ({rainfall} mm) and soil drainage, where the crop {drainage}."
            )
        return interpret_missing_ecocrop_param(param, crop_name)

    if param == "ph":
        soil_ph = safe_value(eco["soil_pH"])
        if soil_ph:
            return (
                f"The repeated occurrence of soil pH is consistent with Ecocrop, which reports an "
                f"optimum soil pH range of {soil_ph} for {crop_name}. This indicates that the model "
                f"captured the preferred soil chemical environment of the crop."
            )
        return interpret_missing_ecocrop_param(param, crop_name)

    return ""

def generate_agronomic_interpretation(crop_name, eco, dominant_params_rep):
    """
    Generate agronomic interpretation using dominant parameters from representative rules.
    """
    
    return "\n\n".join(
        interpret_parameter(param, crop_name, eco)
        for param in dominant_params_rep.keys()
    )

# ============================================================
# Agronomic interpretation
# ============================================================
def classify_dominant_pattern(dominant_params_rep):
    """
    Classify the representative-rule dominant parameters into:
    - nutrient
    - environmental_soil
    - mixed
    """
    
    top_keys = list(dominant_params_rep.keys())

    has_environmental = any(p in ENVIRONMENTAL_PARAMS for p in top_keys)
    has_soil = any(p in SOIL_PARAMS for p in top_keys)
    has_nutrient = any(p in NUTRIENT_PARAMS for p in top_keys)

    if has_nutrient and not has_environmental and not has_soil:
        return "nutrient"

    if (has_environmental or has_soil) and not has_nutrient:
        return "environmental_soil"

    return "mixed"

def build_ecocrop_link_sentence(crop_name, eco, dominant_params_rep):
    """
    Build Ecocrop-based support sentences for environmental and soil parameters.
    """

    sentences = []
    top_keys = list(dominant_params_rep.keys())

    if "temperature" in top_keys:
        temp = safe_value(eco["optimal_temperature"])

        if temp:
            sentences.append(
                f"The importance of temperature aligns with Ecocrop, which reports "
                f"an optimum temperature range of {temp}°C."
            )
        else:
            sentences.append(interpret_missing_ecocrop_param("temperature", crop_name))

    if "humidity" in top_keys:
        humidity = safe_value(eco["humidity_summary"])

        if humidity:
            sentences.append(
                f"The importance of humidity aligns with Ecocrop, which indicates that "
                f"{crop_name} {humidity}."
            )
        else:
            sentences.append(interpret_missing_ecocrop_param("humidity", crop_name))

    if "soil_moisture" in top_keys:
        rainfall = safe_value(eco["optimal_rainfall"])
        drainage = safe_value(eco["drainage_summary"])

        if rainfall and drainage:
            sentences.append(
                f"The occurrence of soil moisture is supported by Ecocrop information on "
                f"annual rainfall ({rainfall} mm) and soil drainage, where the crop "
                f"{drainage}."
            )
        else:
            sentences.append(interpret_missing_ecocrop_param("soil_moisture", crop_name))

    if "ph" in top_keys:
        soil_ph = safe_value(eco["soil_pH"])

        if soil_ph:
            sentences.append(
                f"The importance of soil pH agrees with Ecocrop, which reports an optimum "
                f"soil pH range of {soil_ph}."
            )
        else:
            sentences.append(interpret_missing_ecocrop_param("ph", crop_name))

    return " ".join(sentences)

def build_nutrient_sentence(dominant_params_rep):
    """
    Build nutrient-support sentence for N, P, and K.
    """
    
    nutrient_params = [
        p for p in dominant_params_rep.keys()
        if p in NUTRIENT_PARAMS
    ]

    if not nutrient_params:
        return ""

    nutrient_text = format_param_list(nutrient_params)

    return (
        f"The recurrent appearance of {nutrient_text} further suggests that nutrient availability "
        f"contributed to crop differentiation within the Random Forest model. Since Ecocrop does not "
        f"provide crop-specific nitrogen, phosphorus, or potassium requirements, these nutrient-related "
        f"findings are interpreted using established plant nutrient physiology rather than as fertilizer "
        f"recommendations."
    )

def generate_overall_interpretation(crop_name, eco, dominant_params_rep):
    """
    Generate adaptive overall interpretation using representative-rule dominant parameters.
    """
    
    top_text = format_param_list(list(dominant_params_rep.keys()))
    pattern = classify_dominant_pattern(dominant_params_rep)

    ecocrop_sentence = build_ecocrop_link_sentence(crop_name, eco, dominant_params_rep)
    nutrient_sentence = build_nutrient_sentence(dominant_params_rep)

    if pattern == "environmental_soil":
        return (
            f"Overall, the extracted rules indicate that {crop_name} recommendation was primarily "
            f"characterized by {top_text}. {ecocrop_sentence} Collectively, these findings suggest "
            f"that the Random Forest primarily differentiated {crop_name} based on environmental and "
            f"soil-related conditions that are consistent with the available Ecocrop ecological information."
        )

    if pattern == "nutrient":
        return (
            f"Overall, the extracted rules indicate that {crop_name} recommendation was primarily "
            f"characterized by {top_text}. {nutrient_sentence} Collectively, these findings suggest "
            f"that nutrient availability was the principal factor distinguishing {crop_name} within the "
            f"Random Forest model. These nutrient-related patterns should be interpreted as model-derived "
            f"decision evidence rather than fertilizer recommendations."
        )

    return (
        f"Overall, the extracted rules indicate that {crop_name} recommendation was primarily "
        f"characterized by {top_text}. {ecocrop_sentence} {nutrient_sentence} Collectively, these "
        f"findings suggest that the Random Forest associated {crop_name} with a combination of "
        f"environmental, soil, and nutrient-related conditions using the available ecological and "
        f"physiological evidence."
    )
    
# ============================================================
# User input vs FAO Ecocrop comparison
# ============================================================

def extract_numeric_range(value):
    """
    Extract numeric range from text such as:
    '14-27', '14 – 27', '6.0 to 7.0', '84-97%'.

    Returns:
    (lower, upper) or None.
    """

    clean_value = safe_value(value)

    if clean_value is None:
        return None

    numbers = re.findall(r"\d+(?:\.\d+)?", clean_value)

    if len(numbers) >= 2:
        lower = float(numbers[0])
        upper = float(numbers[1])

        if lower > upper:
            lower, upper = upper, lower

        return lower, upper

    return None


def compare_numeric_to_range(user_value, reference_value, tolerance):
    """
    Compare a numeric user value with an Ecocrop numeric range.
    """

    value_range = extract_numeric_range(reference_value)

    if value_range is None:
        return "ℹ️ Reference only", "Ecocrop information is qualitative or not directly comparable."

    lower, upper = value_range

    if lower <= user_value <= upper:
        return "✅ Suitable", "Within optimum range."

    if (lower - tolerance) <= user_value <= (upper + tolerance):
        return "⚠️ Slightly outside", "Slightly outside the optimum range."

    return "❌ Outside optimum", "Outside the optimum range."


def generate_input_fao_comparison(user_input, crop_name, eco):
    """
    Compare user input values with available FAO Ecocrop information.

    Important:
    - Temperature and pH can be compared directly when numeric ranges exist.
    - Humidity is compared only when Ecocrop provides numeric humidity information.
    - Soil moisture input is not directly equivalent to annual rainfall in mm.
    - N, P, and K are not provided as crop-specific requirements in Ecocrop.
    """

    rows = []

    temp_ref = safe_value(eco["optimal_temperature"])
    temp_status, temp_remarks = compare_numeric_to_range(
        user_input["temperature"],
        temp_ref,
        tolerance=2.0,
    ) if temp_ref else ("ℹ️ Not specified", "Temperature requirement is not specified in Ecocrop.")

    rows.append({
        "Parameter": "Temperature (°C)",
        "Your Input": user_input["temperature"],
        "FAO Ecocrop Reference": temp_ref if temp_ref else "Not specified",
        "Status": temp_status,
        "Remarks": temp_remarks,
    })

    humidity_ref = safe_value(eco["humidity_summary"])
    if humidity_ref and extract_numeric_range(humidity_ref):
        humidity_status, humidity_remarks = compare_numeric_to_range(
            user_input["humidity"],
            humidity_ref,
            tolerance=5.0,
        )
    elif humidity_ref:
        humidity_status, humidity_remarks = (
            "ℹ️ Reference only",
            "Ecocrop provides qualitative humidity information."
        )
    else:
        humidity_status, humidity_remarks = (
            "ℹ️ Not specified",
            "Humidity requirement is not specified in Ecocrop."
        )

    rows.append({
        "Parameter": "Humidity (%)",
        "Your Input": user_input["humidity"],
        "FAO Ecocrop Reference": humidity_ref if humidity_ref else "Not specified",
        "Status": humidity_status,
        "Remarks": humidity_remarks,
    })

    rainfall_ref = safe_value(eco["optimal_rainfall"])
    drainage_ref = safe_value(eco["drainage_summary"])

    if rainfall_ref or drainage_ref:
        moisture_reference = []
        if rainfall_ref:
            moisture_reference.append(f"Rainfall: {rainfall_ref} mm")
        if drainage_ref:
            moisture_reference.append(f"Drainage: {drainage_ref}")

        moisture_status = "ℹ️ Reference only"
        moisture_remarks = "Soil moisture percentage is not directly equivalent to annual rainfall or drainage."
    else:
        moisture_reference = ["Not specified"]
        moisture_status = "ℹ️ Not specified"
        moisture_remarks = "Water-related Ecocrop information is not specified."

    rows.append({
        "Parameter": "Soil moisture (%)",
        "Your Input": user_input["soil_moisture"],
        "FAO Ecocrop Reference": "; ".join(moisture_reference),
        "Status": moisture_status,
        "Remarks": moisture_remarks,
    })

    ph_ref = safe_value(eco["soil_pH"])
    ph_status, ph_remarks = compare_numeric_to_range(
        user_input["ph"],
        ph_ref,
        tolerance=0.5,
    ) if ph_ref else ("ℹ️ Not specified", "Soil pH requirement is not specified in Ecocrop.")

    rows.append({
        "Parameter": "Soil pH",
        "Your Input": user_input["ph"],
        "FAO Ecocrop Reference": ph_ref if ph_ref else "Not specified",
        "Status": ph_status,
        "Remarks": ph_remarks,
    })

    for nutrient in ["N", "P", "K"]:
        rows.append({
            "Parameter": f"{PARAMETER_LABELS[nutrient].capitalize()} ({nutrient})",
            "Your Input": user_input[nutrient],
            "FAO Ecocrop Reference": "Not specified",
            "Status": "ℹ️ Not specified",
            "Remarks": "Ecocrop does not provide crop-specific N, P, or K requirements; interpretation uses plant nutrient physiology.",
        })

    return rows