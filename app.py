import streamlit as st
import requests

# 1. Initialize Streamlit Page Configuration
st.set_page_config(
    page_title="MedSimplify AI",
    page_icon="🏥",
    layout="wide"
)

# 2. Premium Dark Cyber-Medical CSS Injection
st.markdown("""
    <style>
    /* --- Main Deep Blue Gradient Background --- */
    .stApp {
        background: linear-gradient(145deg, #020b14 0%, #061524 50%, #0a1f33 100%) !important;
        color: #ffffff !important;
    }

    /* --- High Contrast Header Typography --- */
    h1, h2, h3, h5, h6, .stMarkdown p {
        color: #ffffff !important;
    }
    
    /* Transforming subtitle to a soft golden tint */
    h5 {
        color: #e2cc8a !important;
        font-weight: 500 !important;
    }
    
    /* --- Native Element Labels Visibility Fix --- */
    label, [data-testid="stWidgetLabel"] p {
        color: #b0c4de !important;
    }

    /* --- Glowing Cyber Card Containers --- */
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background-color: #07192b !important;
        border: 1px solid #143554 !important;
        box-shadow: 0 0 15px rgba(20, 184, 166, 0.15) !important;
        border-radius: 12px !important;
        padding: 25px !important;
        margin-bottom: 15px !important;
    }

    /* --- Drag & Drop Uploader Custom Border and Background --- */
    div[data-testid="stFileUploader"] {
        background-color: #04101c !important;
        border: 2px dashed #143554 !important;
        border-radius: 10px !important;
        padding: 10px !important;
    }

    /* --- Native Streamlit Info Box Override --- */
    div[data-testid="stNotification"] {
        background-color: #051a2e !important;
        border: 1px solid #0f52ba !important;
        border-radius: 8px !important;
        box-shadow: inset 0 0 10px rgba(15, 82, 186, 0.2) !important;
    }
    div[data-testid="stNotification"] p {
        color: #8cb4e6 !important;
    }

    /* --- Custom Soft Coral Browse/Action Button --- */
    div.stButton > button:first-child {
        background-color: #d15248 !important;
        color: #ffffff !important;
        border-radius: 6px !important;
        font-weight: 600 !important;
        padding: 0.5rem 1.5rem !important;
        border: none !important;
        box-shadow: 0 4px 10px rgba(209, 82, 72, 0.3) !important;
        transition: all 0.2s ease-in-out;
    }
    div.stButton > button:first-child:hover {
        background-color: #be4339 !important;
        box-shadow: 0 0 15px rgba(209, 82, 72, 0.6) !important;
        border: none !important;
    }
    
    /* --- Interactive Tab Custom Colors --- */
    .stTabs [data-baseweb="tab-list"] {
        background-color: #04101c !important;
        border-radius: 8px !important;
        padding: 4px !important;
    }
    .stTabs [data-baseweb="tab"] {
        color: #b0c4de !important;
        padding: 8px 16px !important;
    }
    .stTabs [aria-selected="true"] {
        background-color: #143554 !important;
        color: #ffffff !important;
        border-radius: 6px !important;
    }
    
    /* --- Bottom Warning/Disclaimer Styling --- */
    .disclaimer-text {
        color: #7f92a3 !important;
        font-size: 0.85rem !important;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 3. APP BRAND HEADER
# ==========================================
st.title("🏥 MedSimplify AI")
st.markdown("##### Transforming complex medical jargon into clear, actionable patient insights.")
st.markdown("<br>", unsafe_allow_html=True)

# ==========================================
# 4. BALANCED CARD LAYOUT MATRIX
# ==========================================
col_upload, col_dashboard = st.columns(2, gap="large")

# --- LEFT CARD: Upload Document ---
with col_upload:
    with st.container(border=True):
        st.markdown("### 📥 Upload Document")
        
        uploaded_file = st.file_uploader(
            "Drop your lab reports, prescriptions, or scan results here:", 
            type=["jpg", "jpeg", "png"]
        )
        
        # Display analysis activator if a file is present
        if uploaded_file is not None:
            st.image(uploaded_file, caption="Selected File Preview", use_container_width=True)
            submit_button = st.button("Simplify")  # Custom labeled coral action trigger

# --- RIGHT CARD: Patient Dashboard Engine ---
with col_dashboard:
    with st.container(border=True):
        st.markdown("### 📋 Patient Dashboard")
        
        # Case A: App is awaiting file upload input
        if uploaded_file is None:
            st.info("Upload a medical report on the left column and click 'Browse files' to populate this dashboard.")
            
        # Case B: File is ready but action button hasn't been clicked yet
        elif uploaded_file is not None and not 'submit_button' in locals():
            st.warning("Click the coral button on the left to activate AI analysis.")
            
        # Case C: Active Pipeline Execution (File Uploaded + Button Clicked)
        elif uploaded_file is not None and submit_button:
            with st.spinner("Decoding medical parameters..."):
                try:
                    # Package binary streams to pass to the processing endpoint
                    files = {"file": (uploaded_file.name, uploaded_file.getvalue(), uploaded_file.type)}
                    backend_url = "http://127.0.0.1:8000/simplify-report"
                    response = requests.post(backend_url, files=files)
                    
                    if response.status_code == 200:
                        data = response.json()
                        st.success("Analysis complete!")
                        
                        # --- REMOVED TABS STRUCTURE ---
                        # We extract just the text directly instead of building 3 tabs
                        st.markdown("### 💡 Simple Explanation")
                        st.write(data.get("simplified_explanation", "No breakdown available."))
                        
                    else:
                        st.error(f"Server Interface Error: {response.status_code}")
                        
                except requests.exceptions.ConnectionError:
                    st.error("Connection Error: Confirm that your backend server framework is running on port 8000.")

# ==========================================
# 5. FOOTER DISCLAIMER LAYER
# ==========================================
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("---")
st.markdown(
    '<p class="disclaimer-text">⚠️ Disclaimer: This application is an AI prototype intended to simplify medical text for educational awareness. It does not replace professional clinical diagnosis.</p>', 
    unsafe_allow_html=True
)