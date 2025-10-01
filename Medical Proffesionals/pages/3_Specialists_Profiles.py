import streamlit as st
import pandas as pd
from google.cloud import bigquery
import os

# Custom CSS for consistent navigation styling and beautiful specialists UI
st.markdown("""
<style>
    /* Add icons and descriptions to navigation links using CSS pseudo-elements */
    
    /* Style the navigation links with better spacing for icons and descriptions */
    [data-testid="stSidebarNav"] ul li a,
    [data-testid="stSidebarNav"] a {
        padding: 12px 16px !important;
        margin: 5px 0 !important;
        border-radius: 5px !important;
        text-decoration: none !important;
        font-weight: bold !important;
        line-height: 1.2 !important;
        display: flex !important;
        flex-direction: column !important;
        align-items: flex-start !important;
    }
    
    /* Home button - Add house icon and description */
    [data-testid="stSidebarNav"] ul li:nth-child(1) a::before,
    [data-testid="stSidebarNav"] li:nth-child(1) a::before {
        content: "🏠 Home";
        font-weight: bold;
        font-size: 1em;
        margin-bottom: 2px;
    }
    
    [data-testid="stSidebarNav"] ul li:nth-child(1) a::after,
    [data-testid="stSidebarNav"] li:nth-child(1) a::after {
        content: "Welcome & Overview";
        font-size: 0.75em;
        opacity: 0.7;
        font-weight: normal;
        margin-top: 2px;
    }
    
    /* Booking button - Add calendar icon and description */
    [data-testid="stSidebarNav"] ul li:nth-child(2) a::before,
    [data-testid="stSidebarNav"] li:nth-child(2) a::before {
        content: "📅 Booking";
        font-weight: bold;
        font-size: 1em;
        margin-bottom: 2px;
    }
    
    [data-testid="stSidebarNav"] ul li:nth-child(2) a::after,
    [data-testid="stSidebarNav"] li:nth-child(2) a::after {
        content: "Schedule Appointments";
        font-size: 0.75em;
        opacity: 0.7;
        font-weight: normal;
        margin-top: 2px;
    }
    
    /* Admin button - Add admin icon and description */
    [data-testid="stSidebarNav"] ul li:nth-child(3) a::before,
    [data-testid="stSidebarNav"] li:nth-child(3) a::before {
        content: "👨‍💼 Admin";
        font-weight: bold;
        font-size: 1em;
        margin-bottom: 2px;
    }
    
    [data-testid="stSidebarNav"] ul li:nth-child(3) a::after,
    [data-testid="stSidebarNav"] li:nth-child(3) a::after {
        content: "Analytics & Management";
        font-size: 0.75em;
        opacity: 0.7;
        font-weight: normal;
        margin-top: 2px;
    }
    
    /* Specialists button - Add specialists icon and description */
    [data-testid="stSidebarNav"] ul li:nth-child(4) a::before,
    [data-testid="stSidebarNav"] li:nth-child(4) a::before {
        content: "👩‍⚕️ Specialists";
        font-weight: bold;
        font-size: 1em;
        margin-bottom: 2px;
    }
    
    [data-testid="stSidebarNav"] ul li:nth-child(4) a::after,
    [data-testid="stSidebarNav"] li:nth-child(4) a::after {
        content: "Browse Our Doctors";
        font-size: 0.75em;
        opacity: 0.7;
        font-weight: normal;
        margin-top: 2px;
    }
    
    /* Hide the original button text since we're replacing it with ::before */
    [data-testid="stSidebarNav"] ul li a span,
    [data-testid="stSidebarNav"] a span {
        display: none !important;
    }
    
    /* Beautiful Specialists Page Styling */
    .specialists-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2.5rem;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
    }
    
    .filter-section {
        background: rgba(255, 255, 255, 0.95);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1.5rem 0;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        border-left: 5px solid #4facfe;
    }
    
    .specialists-table {
        background: rgba(255, 255, 255, 0.95);
        padding: 1.5rem;
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        margin: 1.5rem 0;
    }
    
    .header-cell {
        font-weight: bold;
        color: #4facfe;
        font-size: 1.1rem;
        margin-bottom: 0.5rem;
    }
    
    .cell {
        padding: 0.5rem 0;
        color: #333;
    }
    
    .specialty-cell {
        color: #667eea;
        font-weight: 500;
    }
    
    .rating-cell {
        color: #4facfe;
        font-weight: bold;
    }
    
    .rating-stars {
        color: #FFD700;
        font-size: 1.2rem;
    }
</style>
""", unsafe_allow_html=True)

# Set up the path to the service account key file - Updated to use your credentials
key_path = os.path.join(os.path.dirname(__file__), "..", "bia712-470518-356a57810dfd.json")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = key_path

# Beautiful Specialists Page Header
st.markdown("""
<div class="specialists-header">
    <h1>👩‍⚕️ Our Medical Specialists</h1>
    <p>Browse our expert medical professionals and book appointments directly</p>
    <p style="font-size: 0.9em; opacity: 0.8;">Qualified • Experienced • Professional</p>
</div>
""", unsafe_allow_html=True)

# ---------- BigQuery loaders ----------
PROJECT_DATASET = "bia712-470518.MedicalFacilityBookingSystem"

@st.cache_data(show_spinner=False)
def load_specialists_bq() -> pd.DataFrame:
    client = bigquery.Client(project="bia712-470518")
    query = f"""
      SELECT
        CAST(SpecialistID AS INT64) AS SpecialistID,
        CAST(FirstName AS STRING)   AS FirstName,
        CAST(LastName  AS STRING)   AS LastName,
        CAST(MedicalSpecialty AS STRING) AS MedicalSpecialty,
        CAST(SpecialistRating AS FLOAT64) AS SpecialistRating
      FROM `{PROJECT_DATASET}.SpecialistsTable`
    """
    return client.query(query).to_dataframe()

# Emoji map
ICON_MAP = {
    "general practitioner": "🩺", "dentist": "🦷", "radiologist": "🩻", "oncologist": "🎗️",
    "neurologist": "🧠", "gynaecologist": "🩺", "gynecologist": "🩺", "pediatrician": "🧸",
    "dermatologist": "🧴", "psychologist": "🧠", "cardiologist": "❤️‍🩹",
    "ophthalmologist": "👁️", "opthalmologist": "👁️"
}
def with_icon(spec: str) -> str:
    if not isinstance(spec, str): return "🏥"
    s = spec.lower()
    for k, e in ICON_MAP.items():
        if k in s: return f"{e} {spec}"
    return f"🏥 {spec}"

# ---------- Load + tidy ----------
try:
    df = load_specialists_bq()
except Exception as e:
    st.error(f"Could not load Specialists from BigQuery. Check credentials/roles. Details: {e}")
    st.stop()

view = pd.DataFrame({
    "ID": df["SpecialistID"].astype(int),
    "Name": df["FirstName"].astype(str).str.strip() + " " + df["LastName"].astype(str).str.strip(),
    "SpecialtyRaw": df["MedicalSpecialty"].astype(str).str.strip(),
})
rating_num = pd.to_numeric(df["SpecialistRating"], errors="coerce").clip(1, 5).round(1)
view["Rating"] = rating_num
view["Stars"]  = rating_num.apply(lambda v: "★"*int(float(v)) if pd.notna(v) else "—")

# ---------- Filters & search ----------
st.markdown("""
<div class="filter-section">
    <h4 style="color: #4facfe; margin-bottom: 1rem;">🔍 Search & Filter Specialists</h4>
</div>
""", unsafe_allow_html=True)

left, right = st.columns([1, 1])
spec_opts = ["All"] + sorted(view["SpecialtyRaw"].dropna().unique())
sel_spec = left.selectbox("Filter by specialty", spec_opts, index=0)
q = right.text_input("Search by name", value="").strip().lower()

filtered = view.copy()
if sel_spec != "All":
    filtered = filtered[filtered["SpecialtyRaw"].str.contains(sel_spec, case=False, na=False)]
if q:
    filtered = filtered[filtered["Name"].str.lower().str.contains(q, na=False)]
filtered = filtered.sort_values(by=["Rating", "Name"], ascending=[False, True], na_position="last")

# ---------- Download ----------
st.download_button(
    "⬇️ Download filtered list as CSV",
    data=filtered[["Name", "SpecialtyRaw", "Rating"]]
         .rename(columns={"SpecialtyRaw":"Specialty"})
         .to_csv(index=False).encode("utf-8"),
    file_name="specialists_filtered.csv",
    mime="text/csv",
)

st.markdown("""
<div class="specialists-table">
    <h3 style="color: #333; text-align: center; margin-bottom: 1.5rem;">📋 Available Specialists</h3>
</div>
""", unsafe_allow_html=True)

st.markdown("<div style='max-height:520px; overflow-y:auto;'>", unsafe_allow_html=True)

RATIOS = [2.6, 3.9, 2.2, 1.3]  # Name | Specialty | Rating | Book

h1, h2, h3, h4 = st.columns(RATIOS)
h1.markdown('<div class="header-cell">Name</div>', unsafe_allow_html=True)
h2.markdown('<div class="header-cell">Specialty</div>', unsafe_allow_html=True)
h3.markdown('<div class="header-cell">Rating</div>', unsafe_allow_html=True)
h4.markdown("")

for _, row in filtered.iterrows():
    c1, c2, c3, c4 = st.columns(RATIOS)
    c1.markdown(f"<span class='cell'>{row['Name']}</span>", unsafe_allow_html=True)
    c2.markdown(f"<span class='cell specialty-cell'>{with_icon(row['SpecialtyRaw'])}</span>", unsafe_allow_html=True)
    c3.markdown(
        f"<span class='cell rating-cell'><span class='rating-stars'>{row['Stars']}</span> ({row['Rating']})</span>",
        unsafe_allow_html=True
    )
    if c4.button("📅 Book", key=f"book_{int(row['ID'])}", type="primary"):
        st.session_state["preselect_spec_id"] = int(row["ID"])
        if hasattr(st, "switch_page"):
            st.switch_page("pages/1_Booking.py")
        else:
            st.success("✅ Specialist preselected! Navigate to **Booking** page from the sidebar to complete your appointment.")
            st.info(f"💡 Selected: {row['Name']} - {row['SpecialtyRaw']}")

st.markdown("</div>", unsafe_allow_html=True)

# Information about booking integration
st.markdown("""
<div style="background: rgba(79, 172, 254, 0.1); border: 2px solid #4facfe; padding: 1.5rem; border-radius: 10px; margin: 2rem 0;">
    <p style="margin: 0; color: #4facfe; font-weight: bold;">
        💡 <strong>Quick Booking:</strong> Click the "📅 Book" button next to any specialist to automatically select them in the booking form!
    </p>
</div>
""", unsafe_allow_html=True)