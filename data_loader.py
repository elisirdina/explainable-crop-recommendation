from pathlib import Path
import pickle
import pandas as pd


# ============================================================
# Project path setup
# ============================================================
APP_DIR = Path(__file__).resolve().parent
RESOURCE_DIR = APP_DIR / "resources"

MODEL_DIR = RESOURCE_DIR / "models"
RULE_DIR = RESOURCE_DIR / "rules"
FAO_DIR = RESOURCE_DIR / "fao"
CROP_IMAGE_DIR = RESOURCE_DIR / "crop_images"

# ============================================================
# File paths
# ============================================================
MODEL_PATH = MODEL_DIR / "random_forest_model.sav"
SCALER_PATH = MODEL_DIR / "scaler.sav"
ENCODER_PATH = MODEL_DIR / "label_encoder.sav"

FREQ_ALL_PATH = RULE_DIR / "Parameter frequency of rules per crop (all)_27.6.2026.csv"
FREQ_TOP3_PATH = RULE_DIR / "Parameter frequency of rules per crop (top 3)_27.6.2026.csv"

ECOCROP_PATH = FAO_DIR / "FAO_GAEZ_ECOCROPs_standardized.csv"

# ============================================================
# File checking
# ============================================================
def check_required_files():
    """
    Check whether all required model and reference files exist.
    Returns a dictionary for Streamlit sidebar display.
    """

    files = {
        "RF model": MODEL_PATH,
        "Scaler": SCALER_PATH,
        "Label encoder": ENCODER_PATH,
        "All-rule frequency": FREQ_ALL_PATH,
        "Representative-rule frequency": FREQ_TOP3_PATH,
        "FAO Ecocrop reference": ECOCROP_PATH,
        "Crop image folder": CROP_IMAGE_DIR,
    }

    return {name: path.exists() for name, path in files.items()}

def require_file(path):
    """
    Raise clear error if required file is missing.
    """

    if not path.exists():
        raise FileNotFoundError(f"Required file not found: {path}")

# ============================================================
# Loaders
# ============================================================
def load_pickle(path):
    require_file(path)

    with open(path, "rb") as file:
        return pickle.load(file)

def load_model_components():
    """
    Load Random Forest model, scaler, and label encoder.
    """

    model = load_pickle(MODEL_PATH)
    scaler = load_pickle(SCALER_PATH)
    encoder = load_pickle(ENCODER_PATH)

    return model, scaler, encoder

def load_reference_tables():
    """
    Load rule frequency tables and FAO Ecocrop table.
    """

    require_file(FREQ_ALL_PATH)
    require_file(FREQ_TOP3_PATH)
    require_file(ECOCROP_PATH)

    freq_df = pd.read_csv(FREQ_ALL_PATH)
    rep_freq_df = pd.read_csv(FREQ_TOP3_PATH)
    ecocrop_df = pd.read_csv(ECOCROP_PATH)

    # Standardize crop names
    freq_df["Predicted Crop"] = freq_df["Predicted Crop"].astype(str).str.lower().str.strip()
    rep_freq_df["Predicted Crop"] = rep_freq_df["Predicted Crop"].astype(str).str.lower().str.strip()
    ecocrop_df["crop"] = ecocrop_df["crop"].astype(str).str.lower().str.strip()

    return freq_df, rep_freq_df, ecocrop_df

# ============================================================
# Crop image retrieval
# ============================================================
def normalize_text(value):
    """
    Normalize text for flexible filename matching.
    """

    return "".join(char.lower() for char in str(value) if char.isalnum())

def find_crop_image(crop_name):
    """
    Find a crop image from CHAPTER 4/SF24 Crops.

    The function supports common image formats and flexible filenames such as:
    apple.jpg, Apple.png, apple_image.jpeg, etc.
    """

    if not CROP_IMAGE_DIR.exists():
        return None

    image_extensions = [".png", ".jpg", ".jpeg", ".webp"]
    crop_key = normalize_text(crop_name)

    for image_path in CROP_IMAGE_DIR.iterdir():
        if image_path.suffix.lower() not in image_extensions:
            continue

        filename_key = normalize_text(image_path.stem)

        if crop_key == filename_key or crop_key in filename_key or filename_key in crop_key:
            return image_path

    return None