import streamlit as st

def apply_custom_css():
    st.markdown(
        """
        <style>
        /* ====================================================
           Main page background
        ==================================================== */
        .stApp {
            background-color: #ffffff;
        }

        /* Reduce top whitespace */
        .block-container {
            padding-top: 2rem;
            padding-bottom: 2rem;
        }

        /* ====================================================
           Sidebar styling
        ==================================================== */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #003f2f 0%, #004533 50%, #00291f 100%);
        }

        section[data-testid="stSidebar"] * {
            color: white !important;
        }

        /* Keep sidebar collapse arrow fixed while scrolling */
        section[data-testid="stSidebar"] div[data-testid="stSidebarHeader"] {
            position: sticky !important;
            top: 0 !important;
            z-index: 9999 !important;
            background: transparent !important;
            border-bottom: none !important;
            box-shadow: none !important;
            height: 3.2rem !important;
            padding-top: 0.45rem !important;
        }

        section[data-testid="stSidebar"] div[data-testid="stSidebarHeader"] button {
            position: absolute !important;
            right: 1rem !important;
            top: 0.75rem !important;
            background-color: rgba(255, 255, 255, 0.10) !important;
            border-radius: 8px !important;
        }

        .sidebar-title {
            font-size: 1.05rem;
            font-weight: 800;
            letter-spacing: 0.4px;
            margin-bottom: 1.1rem;
            line-height: 1.3;
        }

        .sidebar-check-row {
            display: flex;
            align-items: center;
            gap: 0.45rem;
            font-size: 0.88rem;
            margin-bottom: 0.55rem;
            line-height: 1.25;
        }

        .sidebar-section {
            border-top: 1px solid rgba(255, 255, 255, 0.45);
            margin-top: 1.6rem;
            padding-top: 1.4rem;
        }

        .sidebar-section-title {
            font-size: 0.88rem;
            font-weight: 800;
            letter-spacing: 0.3px;
            margin-bottom: 0.9rem;
        }

        .sidebar-text {
            font-size: 0.82rem;
            line-height: 1.55;
        }

        .sidebar-input-box {
            border: 1px solid rgba(145, 210, 157, 0.7);
            border-radius: 8px;
            padding: 0.6rem;
            background-color: rgba(255, 255, 255, 0.05);
        }

        .sidebar-input-row {
            display: flex;
            justify-content: space-between;
            font-size: 0.78rem;
            margin-bottom: 0.38rem;
        }

        .sidebar-model-card {
            border: 1px solid rgba(145, 210, 157, 0.65);
            border-radius: 8px;
            padding: 0.75rem;
            margin-top: 1.2rem;
            background-color: rgba(255, 255, 255, 0.06);
        }

        .sidebar-model-title {
            font-size: 0.82rem;
            font-weight: 800;
            margin-bottom: 0.7rem;
        }

        .sidebar-model-row {
            display: flex;
            justify-content: space-between;
            font-size: 0.68rem;
            margin-bottom: 0.45rem;
        }

        .sidebar-info-box {
            border: 1px solid rgba(145, 210, 157, 0.65);
            border-radius: 8px;
            padding: 0.75rem;
            margin-top: 2rem;
            background-color: rgba(37, 130, 70, 0.35);
            font-size: 0.76rem;
            line-height: 1.45;
        }

        /* ====================================================
           Headings
        ==================================================== */
        h1 {
            color: #0b3d2e;
            font-weight: 800;
            letter-spacing: -0.5px;
        }

        h2, h3 {
            color: #0b3d2e;
        }

        /* ====================================================
           Light green section cards
           Applies to st.container(border=True)
        ==================================================== */
        div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #f8fcf6 !important;
            border: 1px solid #d8ead6 !important;
            border-radius: 14px !important;
            box-shadow: 0px 2px 8px rgba(0, 64, 32, 0.035) !important;
        }

        /* Nested bordered containers, such as crop cards, stay white */
        div[data-testid="stVerticalBlockBorderWrapper"] div[data-testid="stVerticalBlockBorderWrapper"] {
            background-color: #ffffff !important;
            border: 1px solid #dfe7df !important;
        }

        /* ====================================================
           Workflow card
        ==================================================== */
        .workflow-card {
            background-color: #f8fcf6;
            border: 1px solid #d8ead6;
            border-radius: 14px;
            padding: 1.2rem;
            margin-bottom: 1rem;
            box-shadow: 0px 2px 8px rgba(0, 64, 32, 0.035);
        }

        .workflow-row {
            display: flex;
            align-items: center;
            justify-content: space-between;
            text-align: center;
            gap: 10px;
        }

        .workflow-item {
            flex: 1;
            font-size: 0.88rem;
            color: #111827;
        }

        .workflow-icon {
            font-size: 2.3rem;
            line-height: 1.1;
            margin-bottom: 0.25rem;
        }

        .workflow-arrow {
            font-size: 1.9rem;
            color: #87938d;
            padding-top: 1.1rem;
        }

        /* ====================================================
           Crop card design
        ==================================================== */
        .crop-title {
            font-size: 1.55rem;
            font-weight: 800;
            color: #0b3d2e;
            text-align: center;
            margin-bottom: 0.5rem;
        }

        .rank-emoji {
            font-size: 1.35rem;
            margin-right: 0.35rem;
        }

        .star-text {
            color: #f2b705;
            font-size: 1.5rem;
            text-align: center;
            letter-spacing: 2px;
            margin-top: 0.65rem;
            margin-bottom: 0.2rem;
        }

        .confidence-text {
            text-align: center;
            font-weight: 700;
            color: #25352f;
            margin-bottom: 0.7rem;
        }

        .small-muted {
            font-size: 0.88rem;
            color: #6b7280;
        }
        
        /* ====================================================
           Top 3 recommendation section
        ==================================================== */
        .top-rec-section {
            background-color: #f8fcf6;
            border: 1px solid #d8ead6;
            border-radius: 14px;
            padding: 1.25rem;
            margin-top: 1rem;
            margin-bottom: 1rem;
            box-shadow: 0px 2px 8px rgba(0, 64, 32, 0.035);
        }

        .top-rec-caption {
            color: #6b7280;
            font-size: 0.95rem;
            line-height: 1.55;
            margin-top: 0.4rem;
            margin-bottom: 1.4rem;
        }

        .top-crop-grid {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 1.2rem;
            align-items: stretch;
        }

        .top-crop-card {
            background-color: #ffffff;
            border: 1px solid #dfe7df;
            border-radius: 14px;
            padding: 1rem;
            height: 420px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: flex-start;
            box-shadow: 0px 2px 8px rgba(0, 64, 32, 0.025);
        }

        .top-crop-title {
            font-size: 1.45rem;
            font-weight: 800;
            color: #0b3d2e;
            text-align: center;
            margin-bottom: 0.8rem;
            min-height: 2.2rem;
        }

        .rank-emoji {
            font-size: 1.35rem;
            margin-right: 0.35rem;
        }

        .top-crop-image-frame {
            width: 100%;
            height: 205px;
            display: flex;
            align-items: center;
            justify-content: center;
            background-color: #ffffff;
            margin-bottom: 1rem;
        }

        .top-crop-image {
            max-width: 100%;
            max-height: 205px;
            object-fit: contain;
            object-position: center;
            display: block;
        }

        .top-crop-stars {
            color: #f2b705;
            font-size: 1.35rem;
            text-align: center;
            letter-spacing: 2px;
            margin-top: 0.2rem;
            margin-bottom: 0.3rem;
        }

        .top-crop-confidence {
            text-align: center;
            font-weight: 800;
            color: #0b1f1a;
            font-size: 0.98rem;
        }

        .missing-image-box {
            width: 100%;
            height: 205px;
            border: 1px dashed #d1d5db;
            border-radius: 10px;
            display: flex;
            align-items: center;
            justify-content: center;
            color: #6b7280;
            font-size: 0.9rem;
            background-color: #f9fafb;
            margin-bottom: 1rem;
        }

        /* ====================================================
           Recommendation button styling
        ==================================================== */
        div.stButton {
            margin-top: 1.15rem;
        }

        div.stButton > button:first-child {
            background: linear-gradient(90deg, #006b45, #003f2f);
            color: white;
            border-radius: 14px;
            border: none;
            height: 62px;
            padding: 0;
            font-size: 1.22rem;
            font-weight: 900;
            letter-spacing: 0.25px;
            box-shadow: 0px 5px 12px rgba(0, 63, 47, 0.22);
            display: flex;
            align-items: center;
            justify-content: center;
        }

        div.stButton > button:first-child p {
            font-size: 1.22rem !important;
            font-weight: 900 !important;
        }

        div.stButton > button:first-child:hover {
            background: linear-gradient(90deg, #008758, #005c3d);
            color: white;
            border: none;
            box-shadow: 0px 7px 16px rgba(0, 63, 47, 0.30);
        }

        div.stButton > button:first-child:active {
            box-shadow: 0px 4px 10px rgba(0, 63, 47, 0.22);
        }
        
        /* ====================================================
           Metric, dataframe, expander
        ==================================================== */
        div[data-testid="stMetric"] {
            background-color: #f7fbf7;
            border: 1px solid #dfe7df;
            border-radius: 12px;
            padding: 0.8rem;
        }

        div[data-testid="stDataFrame"] {
            border-radius: 12px;
        }

        details {
            border-radius: 10px !important;
        }
        
        /* ====================================================
           Fixed non-adjustable tables
        ==================================================== */
        .fixed-table-wrapper {
            width: 100%;
            overflow-x: hidden;
            border: 1px solid #dfe7df;
            border-radius: 12px;
            background-color: #ffffff;
            margin-top: 0.8rem;
            margin-bottom: 1rem;
        }

        .fixed-table {
            width: 100%;
            table-layout: fixed;
            border-collapse: collapse;
            font-size: 0.90rem;
        }

        .fixed-table th {
            background-color: #f3f6f4;
            color: #374151;
            font-weight: 700;
            text-align: center;
            padding: 0;
            height: 46px;
            border-bottom: 1px solid #dfe7df;
            border-right: 1px solid #e5e7eb;
        }

        .fixed-table td {
            text-align: center;
            vertical-align: middle;
            padding: 0;
            height: 46px;
            border-bottom: 1px solid #edf0ed;
            border-right: 1px solid #edf0ed;
        }

        .fixed-table th:last-child,
        .fixed-table td:last-child {
            border-right: none;
        }

        .fixed-table-cell {
            height: 46px;
            padding: 0 0.65rem;
            display: flex;
            align-items: center;
            justify-content: center;
            text-align: center;
            line-height: 1.20;
            white-space: normal;
            word-break: normal;
            overflow-wrap: anywhere;
            overflow: hidden;
        }

        .fixed-table-cell span {
            display: -webkit-box;
            -webkit-line-clamp: 2;
            -webkit-box-orient: vertical;
            overflow: hidden;
        }

        /* FAO table uses the same row height as recommendation summary */
        .fixed-table-tall th {
            height: 46px;
        }

        .fixed-table-tall td {
            height: 46px;
        }

        .fixed-table-tall .fixed-table-cell {
            height: 46px;
            padding: 0 0.65rem;
        }

        .fixed-table-tall .fixed-table-cell span {
            -webkit-line-clamp: 2;
        }
        
        /* ====================================================
           Parameter frequency bars
        ==================================================== */
        .param-bar-wrapper {
            margin-top: 0.5rem;
        }

        .param-bar-row {
            margin-bottom: 1rem;
        }

        .param-bar-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 0.35rem;
        }

        .param-bar-label {
            font-weight: 600;
            color: #1f2937;
            font-size: 0.95rem;
            text-transform: capitalize;
        }
        
        .param-bar-value {
            font-weight: 700;
            color: #0b3d2e;
            font-size: 0.92rem;
            background-color: #eef7f1;
            border: 1px solid #d8ead6;
            border-radius: 8px;
            padding: 0.12rem 0.5rem;
            min-width: 32px;
            text-align: center;
        }

        .param-bar-track {
            width: 100%;
            height: 12px;
            background-color: #e5e7eb;
            border-radius: 999px;
            overflow: hidden;
        }

        .param-bar-fill {
            height: 100%;
            background: linear-gradient(90deg, #2e8b57, #0b6b45);
            border-radius: 999px;
        }

        
        /* ====================================================
           Decision-support communication
        ==================================================== */
        .recommendation-role {
            display: inline-block;
            font-size: 0.78rem;
            font-weight: 800;
            border-radius: 999px;
            padding: 0.22rem 0.65rem;
            margin-top: -0.25rem;
            margin-bottom: 0.65rem;
            letter-spacing: 0.1px;
        }

        .role-strong {
            color: #064e3b;
            background-color: #d1fae5;
            border: 1px solid #86efac;
        }

        .role-primary {
            color: #075985;
            background-color: #e0f2fe;
            border: 1px solid #7dd3fc;
        }

        .role-viable {
            color: #854d0e;
            background-color: #fef9c3;
            border: 1px solid #fde68a;
        }

        .role-alternative {
            color: #7c2d12;
            background-color: #ffedd5;
            border: 1px solid #fed7aa;
        }

        .role-weak {
            color: #7f1d1d;
            background-color: #fee2e2;
            border: 1px solid #fecaca;
        }

        .decision-summary-card {
            background-color: #f8fcf6;
            border: 1px solid #d8ead6;
            border-radius: 14px;
            padding: 1.25rem;
            margin-top: 1rem;
            margin-bottom: 1rem;
            box-shadow: 0px 2px 8px rgba(0, 64, 32, 0.035);
        }

        .decision-summary-card h3 {
            margin-top: 0;
            margin-bottom: 0.75rem;
            color: #0b3d2e;
        }

        .decision-summary-card p {
            font-size: 0.96rem;
            line-height: 1.6;
            margin-bottom: 0.6rem;
            color: #1f2937;
        }

        </style>
        """,
        unsafe_allow_html=True,
    )