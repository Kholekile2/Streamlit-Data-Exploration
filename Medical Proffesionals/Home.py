import streamlit as st
from PIL import Image
import os

# Page configuration
st.set_page_config(
    page_title="MedCare Booking System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling including navigation buttons
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #2E86AB;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        text-align: center;
        color: #A23B72;
        margin-bottom: 2rem;
    }
    .feature-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        margin: 1rem 0;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .service-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        margin: 0.5rem 0;
        text-align: center;
    }
    .stats-card {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 1.5rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin: 0.5rem 0;
    }
    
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
</style>
""", unsafe_allow_html=True)

# Load and display the medical facilities image
try:
    image_path = os.path.join(os.path.dirname(__file__), "medical-facelities.jpg")
    if os.path.exists(image_path):
        medical_image = Image.open(image_path)
        
        # Create header section with image
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            st.image(medical_image, width=400, caption="Premier Medical Care Services")
    else:
        st.info("🏥 Medical facilities image not found, but the system is ready to serve you!")
except Exception as e:
    st.info("🏥 Welcome to our Medical Booking System!")

# Main header
st.markdown('<h1 class="main-header">🏥 MedCare Booking System</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Your Health, Our Priority - Book with Confidence</p>', unsafe_allow_html=True)

# Main content area
col1, col2 = st.columns([2, 1])

with col1:
    # Welcome section
    st.markdown("""
    <div class="feature-card">
        <h2>🎯 Welcome to Your Health Hub</h2>
        <p>Experience seamless medical specialist booking with our cutting-edge platform. 
        Connect with top-rated healthcare professionals and manage your appointments effortlessly.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Services section
    st.subheader("🏥 Our Services")
    
    services_col1, services_col2 = st.columns(2)
    
    with services_col1:
        st.markdown("""
        <div class="service-card">
            <h3>👨‍⚕️ Specialist Booking</h3>
            <p>Book appointments with certified medical specialists across various fields</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="service-card">
            <h3>⭐ Rating System</h3>
            <p>Choose specialists based on patient reviews and ratings</p>
        </div>
        """, unsafe_allow_html=True)
    
    with services_col2:
        st.markdown("""
        <div class="service-card">
            <h3>📅 Smart Scheduling</h3>
            <p>Real-time availability with intelligent time slot management</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="service-card">
            <h3>🔒 Secure Platform</h3>
            <p>Your health data is protected with enterprise-grade security</p>
        </div>
        """, unsafe_allow_html=True)

with col2:
    # Statistics/Features sidebar
    st.subheader("📊 System Features")
    
    st.markdown("""
    <div class="stats-card">
        <h3>🚀 Quick Booking</h3>
        <p>Book in under 5 minutes</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="stats-card">
        <h3>🎯 Smart Limits</h3>
        <p>Max 3 active bookings per person</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="stats-card">
        <h3>📱 Real-time Updates</h3>
        <p>Live availability checking</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="stats-card">
        <h3>💳 Transparent Pricing</h3>
        <p>R300 - R1000 per consultation</p>
    </div>
    """, unsafe_allow_html=True)

# How it works section
st.markdown("---")
st.subheader("🔄 How It Works")

step_col1, step_col2, step_col3, step_col4 = st.columns(4)

with step_col1:
    st.markdown("""
    **Step 1: Enter Details** 📝  
    Provide your personal information and contact details
    """)

with step_col2:
    st.markdown("""
    **Step 2: Choose Specialist** 👨‍⚕️  
    Select from our certified medical professionals
    """)

with step_col3:
    st.markdown("""
    **Step 3: Pick Time** ⏰  
    Choose from available time slots that fit your schedule
    """)

with step_col4:
    st.markdown("""
    **Step 4: Confirm** ✅  
    Review and confirm your appointment booking
    """)

# Call to action
st.markdown("---")
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown("""
    <div class="feature-card">
        <h2>🚀 Ready to Get Started?</h2>
        <p>Navigate using the <strong>beautiful styled navigation buttons</strong> in the sidebar!</p>
        <p>Experience premium healthcare with our enhanced navigation system!</p>
    </div>
    """, unsafe_allow_html=True)

# Enhanced sidebar
st.sidebar.markdown("""
<div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px; color: white; margin-bottom: 1rem;">
    <h2>🧭 Navigation</h2>
    <p>Use the navigation links above</p>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("""
### 💡 Tips
- Complete all booking fields for best experience
- Check specialist ratings before booking
- Remember the 3-booking limit per person

### 🆘 Need Help?
Contact our support team for assistance with bookings or technical issues.
""")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #666; margin-top: 2rem;">
    <p>🏥 <strong>MedCare Booking System</strong> | Powered by Streamlit & BigQuery | Your Health, Our Technology</p>
</div>
""", unsafe_allow_html=True)
