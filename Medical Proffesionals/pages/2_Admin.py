import os
import pandas as pd
from google.cloud import bigquery
import hashlib
import streamlit as st
import plotly.express as px

# Custom CSS for consistent navigation styling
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
</style>
""", unsafe_allow_html=True)

# Set up the path to the service account key file - Updated to use your credentials
key_path = os.path.join(os.path.dirname(__file__), "..", "bia712-470518-356a57810dfd.json")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = key_path

# Initialize BigQuery client
client = bigquery.Client(project="bia712-470518")

# Define your dataset and table ID - Update these to match your BigQuery setup
dataset_id = 'bia712-470518.MedicalFacilityBookingSystem'  # Your dataset ID
table_id = f"{dataset_id}.AdminUsersTable"         # Full table reference

# Temporary directory for saving files
temp_dir = "temp_files"
os.makedirs(temp_dir, exist_ok=True)

# Helper function to hash passwords
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Function to check if the user exists in BigQuery
def check_user(username, password):
    query = f"""
    SELECT * FROM `{table_id}`
    WHERE username = '{username}' AND password = '{hash_password(password)}'
    """
    query_job = client.query(query)
    results = query_job.result()
    return len(list(results)) > 0

# Function to register a new user
def register_user(username, password):
    # Save the data to a temporary CSV file
    temp_file = os.path.join(temp_dir, "temp_user_data.csv")
    df = pd.DataFrame([{
        "username": username,
        "password": hash_password(password)
    }])
    df.to_csv(temp_file, index=False)

    # Define the schema explicitly
    job_config = bigquery.LoadJobConfig(
        schema=[
            bigquery.SchemaField("username", "STRING"),
            bigquery.SchemaField("password", "STRING"),
        ],
        source_format=bigquery.SourceFormat.CSV,
        skip_leading_rows=1,  # Skip the header row in the CSV
        write_disposition=bigquery.WriteDisposition.WRITE_APPEND  # Append to the existing table
    )

    # Load the CSV file into BigQuery
    with open(temp_file, "rb") as source_file:
        job = client.load_table_from_file(source_file, table_id, job_config=job_config)
    job.result()  # Wait for the load job to complete

    # Cleanup temporary file
    os.remove(temp_file)

    return job.errors is None

# ################### DATA ANALYSIS FUNCTIONS GO HERE ##########################

def get_booking_trends():
    query = """
    SELECT 
        A.SpecialistID, 
        A.FirstName, 
        A.LastName, 
        COUNT(B.BookingID) as TotalBookings
    FROM 
        `bia712-470518.MedicalFacilityBookingSystem.BookingsTable` B
    JOIN 
        `bia712-470518.MedicalFacilityBookingSystem.SpecialistsTable` A
    ON 
        B.SpecialistID = A.SpecialistID
    GROUP BY 
        A.SpecialistID, A.FirstName, A.LastName
    ORDER BY 
        TotalBookings DESC
    """
    query_job = client.query(query)
    result = query_job.result()
    booking_data = [{"Specialist": f"{row['FirstName']} {row['LastName']}", "TotalBookings": row["TotalBookings"]} for row in result]
    return pd.DataFrame(booking_data)

def get_amounts_per_month():
    query = """
    SELECT 
        D.Year, 
        D.Month, 
        SUM(B.BookingAmount) as TotalAmount
    FROM 
        `bia712-470518.MedicalFacilityBookingSystem.BookingsTable` B
    JOIN 
        `bia712-470518.MedicalFacilityBookingSystem.DatesTable` D
    ON 
        B.DateKey = D.DateKey
    GROUP BY 
        D.Year, D.Month
    ORDER BY 
        D.Year, D.Month
    """
    query_job = client.query(query)
    result = query_job.result()
    
    amounts_data = [{"YearMonth": f"{row['Year']}-{row['Month']:02d}", 
                     "TotalAmount": row["TotalAmount"]} for row in result]
    return pd.DataFrame(amounts_data)

def get_booking_counts_per_timeslot():
    query = """
    SELECT 
        T.StartTime, 
        COUNT(B.BookingID) as BookingCount
    FROM 
        `bia712-470518.MedicalFacilityBookingSystem.BookingsTable` B
    JOIN 
        `bia712-470518.MedicalFacilityBookingSystem.TimeslotsTable` T
    ON 
        B.TimeSlotID = T.TimeSlotID
    GROUP BY 
        T.StartTime
    ORDER BY 
        T.StartTime
    """
    query_job = client.query(query)
    result = query_job.result()
    
    timeslot_data = [{"StartTime": row["StartTime"], 
                      "BookingCount": row["BookingCount"]} for row in result]
    return pd.DataFrame(timeslot_data)

# ################### END: DATA ANALYSIS FUNCTIONS GO HERE ##########################

# Enhanced CSS for Login/Registration UI
if "logged_in" not in st.session_state or not st.session_state["logged_in"]:
    st.markdown("""
    <style>
        .login-container {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 3rem 2rem;
            border-radius: 20px;
            color: white;
            text-align: center;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
            margin: 2rem 0;
        }
        .login-header {
            font-size: 2.5rem;
            font-weight: bold;
            margin-bottom: 0.5rem;
            color: white;
        }
        .login-subtitle {
            font-size: 1.1rem;
            opacity: 0.9;
            margin-bottom: 2rem;
        }
        .auth-tabs {
            background: rgba(255, 255, 255, 0.1);
            border-radius: 15px;
            padding: 1rem;
            margin-bottom: 2rem;
        }
        .form-section {
            background: rgba(255, 255, 255, 0.95);
            border-radius: 15px;
            padding: 2rem;
            color: #333;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        }
        .welcome-card {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            padding: 2rem;
            border-radius: 15px;
            color: white;
            text-align: center;
            margin-bottom: 1rem;
        }
        .security-note {
            background: rgba(255, 255, 255, 0.1);
            border-left: 4px solid #00f2fe;
            padding: 1rem;
            border-radius: 0 10px 10px 0;
            margin-top: 1rem;
            font-size: 0.9rem;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Main login container
    col1, col2, col3 = st.columns([1, 2, 1])
    
    with col2:
        st.markdown("""
        <div class="login-container">
            <h1 class="login-header">👨‍💼 Admin Access</h1>
            <p class="login-subtitle">Secure portal for data analytics and system management</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Authentication tabs
        st.markdown('<div class="auth-tabs">', unsafe_allow_html=True)
        
        # Enhanced tab selection
        tab_col1, tab_col2 = st.columns(2)
        with tab_col1:
            login_selected = st.button("🔐 Login", use_container_width=True, type="primary" if st.session_state.get("auth_tab", "login") == "login" else "secondary")
        with tab_col2:
            register_selected = st.button("📝 Register", use_container_width=True, type="primary" if st.session_state.get("auth_tab", "login") == "register" else "secondary")
        
        # Set the selected tab
        if login_selected:
            st.session_state["auth_tab"] = "login"
        elif register_selected:
            st.session_state["auth_tab"] = "register"
        elif "auth_tab" not in st.session_state:
            st.session_state["auth_tab"] = "login"
            
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Form section
        st.markdown('<div class="form-section">', unsafe_allow_html=True)
        
        if st.session_state["auth_tab"] == "login":
            st.markdown("### 🔐 Administrator Login")
            st.markdown("*Enter your credentials to access the analytics dashboard*")
            
            with st.form("login_form"):
                username = st.text_input("👤 Username", placeholder="Enter your username")
                password = st.text_input("🔒 Password", type="password", placeholder="Enter your password")
                
                col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 1])
                with col_btn2:
                    login_submit = st.form_submit_button("🚀 Sign In", use_container_width=True, type="primary")
                
                if login_submit:
                    if username and password:
                        with st.spinner("🔍 Verifying credentials..."):
                            if check_user(username, password):
                                st.session_state["logged_in"] = True
                                st.session_state["username"] = username
                                st.success("✅ Login successful! Welcome back!")
                                st.balloons()
                                st.rerun()
                            else:
                                st.error("❌ Invalid username or password. Please try again.")
                    else:
                        st.warning("⚠️ Please fill in all fields.")
            
            st.markdown("""
            <div class="security-note">
                🛡️ <strong>Security Note:</strong> Your credentials are encrypted and stored securely in BigQuery.
            </div>
            """, unsafe_allow_html=True)
        
        else:  # Register tab
            st.markdown("### 📝 New Administrator Registration")
            st.markdown("*Create your admin account to access system analytics*")
            
            with st.form("register_form"):
                username = st.text_input("👤 Choose Username", placeholder="Create a unique username")
                password = st.text_input("🔒 Create Password", type="password", placeholder="Create a secure password")
                confirm_password = st.text_input("🔒 Confirm Password", type="password", placeholder="Confirm your password")
                
                col_btn1, col_btn2, col_btn3 = st.columns([0.5, 2, 0.5])
                with col_btn2:
                    register_submit = st.form_submit_button("✨ Create Account", use_container_width=True, type="primary")
                
                if register_submit:
                    if username and password and confirm_password:
                        if password == confirm_password:
                            if len(password) >= 6:
                                with st.spinner("🔧 Creating your account..."):
                                    if register_user(username, password):
                                        st.session_state["logged_in"] = True
                                        st.session_state["username"] = username
                                        st.success("🎉 Account created successfully! Welcome aboard!")
                                        st.balloons()
                                        st.rerun()
                                    else:
                                        st.error("❌ Registration failed. Username might already exist.")
                            else:
                                st.warning("⚠️ Password must be at least 6 characters long.")
                        else:
                            st.error("❌ Passwords do not match. Please try again.")
                    else:
                        st.warning("⚠️ Please fill in all fields.")
            
            st.markdown("""
            <div class="security-note">
                🔐 <strong>Password Requirements:</strong> Minimum 6 characters. Choose a strong, unique password.
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    # Welcome information
    col1, col2, col3 = st.columns([0.5, 3, 0.5])
    with col2:
        st.markdown("""
        <div class="welcome-card">
            <h3>🎯 Admin Dashboard Features</h3>
            <p>📊 <strong>Booking Analytics</strong> - Track specialist performance and trends</p>
            <p>💰 <strong>Revenue Analysis</strong> - Monitor monthly booking amounts</p>
            <p>⏰ <strong>Time Slot Insights</strong> - Optimize scheduling efficiency</p>
            <p>📈 <strong>Data Visualization</strong> - Interactive charts and graphs</p>
        </div>
        """, unsafe_allow_html=True)
else:
    # Enhanced CSS for Analytics Dashboard
    st.markdown("""
    <style>
        .dashboard-header {
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 2rem;
            border-radius: 15px;
            color: white;
            text-align: center;
            margin-bottom: 2rem;
        }
        .analytics-card {
            background: rgba(255, 255, 255, 0.95);
            padding: 1.5rem;
            border-radius: 10px;
            box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
            margin-bottom: 2rem;
        }
        .metric-card {
            background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
            padding: 1.5rem;
            border-radius: 10px;
            color: white;
            text-align: center;
            margin: 0.5rem 0;
        }
        .logout-container {
            text-align: center;
            margin-top: 3rem;
        }
    </style>
    """, unsafe_allow_html=True)
    
    # Dashboard Header
    st.markdown("""
    <div class="dashboard-header">
        <h1>📊 Analytics Dashboard</h1>
        <p>Welcome back, {}! Comprehensive insights into your medical booking system.</p>
    </div>
    """.format(st.session_state.get("username", "Administrator")), unsafe_allow_html=True)
    
    # Key Metrics Row
    col1, col2, col3, col4 = st.columns(4)
    
    # Get data for metrics
    booking_trends_df = get_booking_trends()
    amounts_per_month_df = get_amounts_per_month()
    counts_per_timeslot_df = get_booking_counts_per_timeslot()
    
    with col1:
        total_bookings = booking_trends_df['TotalBookings'].sum()
        st.markdown("""
        <div class="metric-card">
            <h3>📅 Total Bookings</h3>
            <h2>{}</h2>
        </div>
        """.format(total_bookings), unsafe_allow_html=True)
    
    with col2:
        total_revenue = amounts_per_month_df['TotalAmount'].sum()
        st.markdown("""
        <div class="metric-card">
            <h3>💰 Total Revenue</h3>
            <h2>R{:,}</h2>
        </div>
        """.format(int(total_revenue)), unsafe_allow_html=True)
    
    with col3:
        top_specialist = booking_trends_df.loc[0, 'Specialist'] if len(booking_trends_df) > 0 else "N/A"
        st.markdown("""
        <div class="metric-card">
            <h3>⭐ Top Specialist</h3>
            <h4>{}</h4>
        </div>
        """.format(top_specialist), unsafe_allow_html=True)
    
    with col4:
        avg_booking_value = total_revenue / total_bookings if total_bookings > 0 else 0
        st.markdown("""
        <div class="metric-card">
            <h3>💳 Avg Booking</h3>
            <h2>R{:,.0f}</h2>
        </div>
        """.format(avg_booking_value), unsafe_allow_html=True)
    
    # Charts Section
    st.markdown('<div class="analytics-card">', unsafe_allow_html=True)
    st.subheader("📈 Specialist Performance Analysis")
    
    # Enhanced Specialist Booking Trends Chart
    if len(booking_trends_df) > 0:
        # Create color mapping: lowest = red, highest = green, others = gradient
        min_bookings = booking_trends_df['TotalBookings'].min()
        max_bookings = booking_trends_df['TotalBookings'].max()
        
        # Create color list based on booking values
        colors = []
        for booking_count in booking_trends_df['TotalBookings']:
            if booking_count == min_bookings:
                colors.append('#FF6B6B')  # Red for lowest
            elif booking_count == max_bookings:
                colors.append('#4ECDC4')  # Green for highest
            else:
                # Gradient between yellow and orange for middle values
                ratio = (booking_count - min_bookings) / (max_bookings - min_bookings) if max_bookings != min_bookings else 0.5
                colors.append(f'rgba({int(255 - 100*ratio)}, {int(180 + 75*ratio)}, 66, 0.8)')
        
        fig_specialists = px.bar(
            booking_trends_df, 
            x='Specialist', 
            y='TotalBookings',
            title='🏆 Booking Performance by Medical Specialist',
            labels={'TotalBookings': 'Total Bookings', 'Specialist': 'Medical Specialist'},
            color='TotalBookings',
            color_continuous_scale=['#FF6B6B', '#FFE66D', '#4ECDC4'],  # Red to Yellow to Green
            text='TotalBookings'
        )
        
        fig_specialists.update_traces(
            texttemplate='%{text}', 
            textposition='outside',
            hovertemplate='<b>%{x}</b><br>Bookings: %{y}<br><extra></extra>'
        )
        
        fig_specialists.update_layout(
            showlegend=False,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12),
            title_x=0.5,
            xaxis=dict(tickangle=45),
            height=500
        )
        
        st.plotly_chart(fig_specialists, use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Revenue Analysis
    st.markdown('<div class="analytics-card">', unsafe_allow_html=True)
    st.subheader("💰 Revenue Trends Analysis")
    
    if len(amounts_per_month_df) > 0:
        # Enhanced Line Chart with gradient fill
        fig_revenue = px.line(
            amounts_per_month_df, 
            x='YearMonth', 
            y='TotalAmount',
            title='📊 Monthly Revenue Performance Trends',
            labels={'TotalAmount': 'Revenue (R)', 'YearMonth': 'Month'}
        )
        
        # Add gradient fill and enhanced styling
        fig_revenue.update_traces(
            line=dict(color='#667eea', width=4),
            fill='tonexty',
            fillcolor='rgba(102, 126, 234, 0.1)',
            hovertemplate='<b>%{x}</b><br>Revenue: R%{y:,.0f}<br><extra></extra>'
        )
        
        fig_revenue.update_layout(
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12),
            title_x=0.5,
            xaxis=dict(showgrid=True, gridcolor='rgba(128,128,128,0.2)'),
            yaxis=dict(showgrid=True, gridcolor='rgba(128,128,128,0.2)'),
            height=400
        )
        
        st.plotly_chart(fig_revenue, use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Time Slot Analysis
    st.markdown('<div class="analytics-card">', unsafe_allow_html=True)
    st.subheader("⏰ Peak Hours Analysis")
    
    if len(counts_per_timeslot_df) > 0:
        # Enhanced Time Slot Chart with dynamic colors
        min_count = counts_per_timeslot_df['BookingCount'].min()
        max_count = counts_per_timeslot_df['BookingCount'].max()
        
        fig_timeslots = px.bar(
            counts_per_timeslot_df, 
            x='StartTime', 
            y='BookingCount',
            title='🕐 Booking Distribution by Time Slots',
            labels={'BookingCount': 'Number of Bookings', 'StartTime': 'Time Slot'},
            color='BookingCount',
            color_continuous_scale=['#FF6B6B', '#FFE66D', '#4ECDC4'],  # Red to Yellow to Green
            text='BookingCount'
        )
        
        fig_timeslots.update_traces(
            texttemplate='%{text}', 
            textposition='outside',
            hovertemplate='<b>%{x}</b><br>Bookings: %{y}<br><extra></extra>'
        )
        
        fig_timeslots.update_layout(
            showlegend=False,
            plot_bgcolor='rgba(0,0,0,0)',
            paper_bgcolor='rgba(0,0,0,0)',
            font=dict(size=12),
            title_x=0.5,
            height=400
        )
        
        st.plotly_chart(fig_timeslots, use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Data Tables Section
    with st.expander("📋 View Raw Data Tables"):
        tab1, tab2, tab3 = st.tabs(["Specialist Data", "Revenue Data", "Time Slot Data"])
        
        with tab1:
            st.dataframe(booking_trends_df, use_container_width=True)
        
        with tab2:
            st.dataframe(amounts_per_month_df, use_container_width=True)
            
        with tab3:
            st.dataframe(counts_per_timeslot_df, use_container_width=True)
    
    # Logout Section
    st.markdown('<div class="logout-container">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns([2, 1, 2])
    with col2:
        if st.button("🚪 Logout", use_container_width=True, type="secondary"):
            st.session_state["logged_in"] = False
            st.rerun()  # Refresh the page to show the login form
    st.markdown('</div>', unsafe_allow_html=True)
