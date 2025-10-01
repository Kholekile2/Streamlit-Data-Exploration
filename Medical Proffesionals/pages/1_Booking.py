import streamlit as st
from google.cloud import bigquery
from datetime import date
import os
import random
import pandas as pd

# Custom CSS for consistent navigation styling and beautiful booking UI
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
    
    /* Beautiful Booking Page Styling */
    .booking-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2.5rem;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.2);
    }
    
    .booking-step {
        background: rgba(255, 255, 255, 0.95);
        padding: 1rem 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        border-left: 5px solid #4facfe;
    }
    
    .step-number {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        color: white;
        border-radius: 50%;
        width: 30px;
        height: 30px;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: bold;
        margin-right: 0.8rem;
        font-size: 1rem;
    }
    
    .step-title {
        color: #333;
        font-size: 1.2rem;
        font-weight: bold;
        margin-bottom: 0.3rem;
        display: flex;
        align-items: center;
    }
    
    .confirmation-card {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        margin: 1.5rem 0;
    }
    
    .info-card {
        background: rgba(79, 172, 254, 0.1);
        border: 2px solid #4facfe;
        padding: 1.5rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
    
    .success-card {
        background: linear-gradient(135deg, #4ECDC4 0%, #44A08D 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 2rem 0;
    }
    
    .warning-card {
        background: linear-gradient(135deg, #FFE66D 0%, #FF6B6B 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin: 2rem 0;
    }
    
    .booking-summary {
        background: rgba(255, 255, 255, 0.95);
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        margin: 2rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Set up the path to the service account key file - Updated to use your credentials
key_path = os.path.join(os.path.dirname(__file__), "..", "bia712-470518-356a57810dfd.json")
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = key_path

# Set up BigQuery client
client = bigquery.Client(project="bia712-470518")

# Temporary directory for saving files
temp_dir = "temp_files"
os.makedirs(temp_dir, exist_ok=True)

# Function to insert data into BigQuery from a DataFrame
def insert_data_to_bigquery(table_id, data):
    temp_file = os.path.join(temp_dir, f"temp_{table_id.split('.')[-1]}.csv")
    df = pd.DataFrame([data])
    df.to_csv(temp_file, index=False)

    # Define the schema explicitly if needed (you can autodetect or specify)
    job_config = bigquery.LoadJobConfig(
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

# Function to get the next unique ID
def get_next_id(table_name, id_column):
    query = f"""
    SELECT MAX({id_column}) AS max_id FROM `bia712-470518.MedicalFacilityBookingSystem.{table_name}`
    """
    query_job = client.query(query)
    result = query_job.result()
    max_id = None
    for row in result:
        max_id = row["max_id"]
    if max_id is None:
        return 1  # Start from 1 if there are no records
    else:
        return max_id + 1

# Function to get specialist types from BigQuery
@st.cache_data
def get_specialist_types():
    query = """
    SELECT DISTINCT MedicalSpecialty FROM `bia712-470518.MedicalFacilityBookingSystem.SpecialistsTable`
    """
    query_job = client.query(query)
    result = query_job.result()
    specialist_types = [row["MedicalSpecialty"] for row in result]
    return specialist_types

# Function to get all specialists of a certain type (for selection)
@st.cache_data
def get_specialists_by_type(specialist_type):
    query = f"""
    SELECT SpecialistID, FirstName, LastName, SpecialistRating
    FROM `bia712-470518.MedicalFacilityBookingSystem.SpecialistsTable`
    WHERE MedicalSpecialty = '{specialist_type}'
    ORDER BY FirstName, LastName
    """
    query_job = client.query(query)
    result = query_job.result()
    specialists = [{"SpecialistID": row["SpecialistID"],
                   "FirstName": row["FirstName"],
                   "LastName": row["LastName"],
                   "Rating": row["SpecialistRating"],
                   "Display": f"{row['FirstName']} {row['LastName']} - {row['SpecialistRating']} stars"} for row in result]
    return specialists

# Function to get available time slots for a specific specialist ID and date
@st.cache_data
def get_available_time_slots_for_specialist(specialist_id, selected_date):
    query = f"""
    SELECT DISTINCT T.StartTime 
    FROM `bia712-470518.MedicalFacilityBookingSystem.TimeslotsTable` T
    WHERE T.StartTime NOT IN (
        SELECT T2.StartTime
        FROM `bia712-470518.MedicalFacilityBookingSystem.BookingsTable` B
        JOIN `bia712-470518.MedicalFacilityBookingSystem.DatesTable` D
        ON B.DateKey = D.DateKey
        JOIN `bia712-470518.MedicalFacilityBookingSystem.TimeslotsTable` T2
        ON B.TimeSlotID = T2.TimeSlotID
        WHERE B.SpecialistID = {specialist_id}
        AND D.Year = EXTRACT(YEAR FROM DATE '{selected_date}')
        AND D.Month = EXTRACT(MONTH FROM DATE '{selected_date}')
        AND D.Day = EXTRACT(DAY FROM DATE '{selected_date}')
    )
    ORDER BY T.StartTime
    """
    query_job = client.query(query)
    result = query_job.result()
    available_slots = [row["StartTime"] for row in result]
    return available_slots

# Function to get all time slots from BigQuery (used when no specialist is selected yet)
@st.cache_data
def get_all_time_slots():
    query = """
    SELECT DISTINCT StartTime FROM `bia712-470518.MedicalFacilityBookingSystem.TimeslotsTable`
    ORDER BY StartTime
    """
    query_job = client.query(query)
    result = query_job.result()
    time_slots = [row["StartTime"] for row in result]
    return time_slots

# Function to check if the client already exists
def check_client_exists(first_name, last_name, contact):
    query = f"""
    SELECT ClientID FROM `bia712-470518.MedicalFacilityBookingSystem.ClientsTable`
    WHERE FirstName = '{first_name}' AND LastName = '{last_name}' AND ClientContact = '{contact}'
    """
    query_job = client.query(query)
    result = query_job.result()
    client_id = None
    for row in result:
        client_id = row["ClientID"]
    return client_id

# Function to check booking count for a person (by email and phone number)
def check_booking_limit(contact_email, cell_number):
    query = f"""
    SELECT COUNT(B.BookingID) as booking_count
    FROM `bia712-470518.MedicalFacilityBookingSystem.BookingsTable` B
    JOIN `bia712-470518.MedicalFacilityBookingSystem.ClientsTable` C
    ON B.ClientID = C.ClientID
    WHERE C.ClientContact = '{contact_email}' OR CAST(C.ClientCellNumber AS STRING) = '{cell_number}'
    """
    query_job = client.query(query)
    result = query_job.result()
    booking_count = 0
    for row in result:
        booking_count = row["booking_count"]
    return booking_count

# Function to get existing bookings for a person (for display purposes)
def get_existing_bookings(contact_email, cell_number):
    query = f"""
    SELECT 
        B.BookingID,
        S.FirstName as DoctorFirstName,
        S.LastName as DoctorLastName,
        S.MedicalSpecialty,
        D.Year, D.Month, D.Day,
        T.StartTime,
        B.BookingAmount
    FROM `bia712-470518.MedicalFacilityBookingSystem.BookingsTable` B
    JOIN `bia712-470518.MedicalFacilityBookingSystem.ClientsTable` C ON B.ClientID = C.ClientID
    JOIN `bia712-470518.MedicalFacilityBookingSystem.SpecialistsTable` S ON B.SpecialistID = S.SpecialistID
    JOIN `bia712-470518.MedicalFacilityBookingSystem.DatesTable` D ON B.DateKey = D.DateKey
    JOIN `bia712-470518.MedicalFacilityBookingSystem.TimeslotsTable` T ON B.TimeSlotID = T.TimeSlotID
    WHERE C.ClientContact = '{contact_email}' OR CAST(C.ClientCellNumber AS STRING) = '{cell_number}'
    ORDER BY D.Year DESC, D.Month DESC, D.Day DESC, T.StartTime DESC
    """
    query_job = client.query(query)
    result = query_job.result()
    bookings = []
    for row in result:
        bookings.append({
            "BookingID": row["BookingID"],
            "Doctor": f"{row['DoctorFirstName']} {row['DoctorLastName']}",
            "Specialty": row["MedicalSpecialty"],
            "Date": f"{row['Year']}-{row['Month']:02d}-{row['Day']:02d}",
            "Time": row["StartTime"],
            "Amount": row["BookingAmount"]
        })
    return bookings

# Function to get or create a date key for DatesTable
def get_date_key(selected_date):
    query = f"""
    SELECT DateKey FROM `bia712-470518.MedicalFacilityBookingSystem.DatesTable`
    WHERE Year = {selected_date.year} AND Month = {selected_date.month} AND Day = {selected_date.day}
    """
    query_job = client.query(query)
    result = query_job.result()
    date_key = None
    for row in result:
        date_key = row["DateKey"]
    if date_key is None:
        # Create a new DateKey if it doesn't exist
        date_key = selected_date.strftime("%Y%m%d")
        st.info(f"Creating new date entry for {selected_date}")
    return date_key

# Function to get specialist specialty by ID (for preselection)
def get_specialist_specialty(specialist_id):
    query = f"""
    SELECT MedicalSpecialty FROM `bia712-470518.MedicalFacilityBookingSystem.SpecialistsTable`
    WHERE SpecialistID = {specialist_id}
    """
    query_job = client.query(query)
    result = query_job.result()
    for row in result:
        return row["MedicalSpecialty"]
    return None

# Function to get specialist details by ID (for preselection)
def get_specialist_by_id(specialist_id):
    query = f"""
    SELECT SpecialistID, FirstName, LastName, SpecialistRating, MedicalSpecialty
    FROM `bia712-470518.MedicalFacilityBookingSystem.SpecialistsTable`
    WHERE SpecialistID = {specialist_id}
    """
    query_job = client.query(query)
    result = query_job.result()
    for row in result:
        return {
            "SpecialistID": row["SpecialistID"],
            "FirstName": row["FirstName"],
            "LastName": row["LastName"],
            "Rating": row["SpecialistRating"],
            "MedicalSpecialty": row["MedicalSpecialty"],
            "Display": f"{row['FirstName']} {row['LastName']} - {row['SpecialistRating']} stars"
        }
    return None

# Beautiful Booking Page Header
st.markdown("""
<div class="booking-header">
    <h1>📅 Book Your Medical Appointment</h1>
    <p>Schedule your consultation with our expert medical specialists</p>
    <p style="font-size: 0.9em; opacity: 0.8;">Easy • Fast • Secure</p>
</div>
""", unsafe_allow_html=True)

# Check if specialist was preselected and show confirmation
if st.session_state.get("preselect_spec_id"):
    preselected_specialist = get_specialist_by_id(st.session_state["preselect_spec_id"])
    if preselected_specialist:
        st.markdown(f"""
        <div style="background: linear-gradient(135deg, #4ECDC4 0%, #44A08D 100%); 
                    padding: 1rem; border-radius: 10px; color: white; text-align: center; margin: 1rem 0;">
            <h4 style="margin: 0;">✨ Specialist Pre-Selected!</h4>
            <p style="margin: 0.5rem 0 0 0;">
                <strong>Dr. {preselected_specialist['FirstName']} {preselected_specialist['LastName']}</strong> 
                - {preselected_specialist['MedicalSpecialty']} 
                ({preselected_specialist['Rating']} ⭐)
            </p>
        </div>
        """, unsafe_allow_html=True)

# Step 1: User enters their own details
st.markdown("""
<div class="booking-step">
    <div class="step-title">
        <span class="step-number">1</span>
        👤 Enter Your Personal Details
    </div>
</div>
""", unsafe_allow_html=True)
first_name = st.text_input("First Name")
last_name = st.text_input("Last Name")
contact = st.text_input("Contact Email")
cell_number = st.text_input("Cell Number")

# Step 2: User selects the specialist type
st.markdown("""
<div class="booking-step">
    <div class="step-title">
        <span class="step-number">2</span>
        🩺 Select Your Medical Specialist
    </div>
</div>
""", unsafe_allow_html=True)

# Check if a specialist was preselected from the Specialists page
preselected_spec_id = st.session_state.get("preselect_spec_id", None)

try:
    specialist_types = get_specialist_types()
    if specialist_types:
        # If a specialist was preselected, get their specialty and set it as default
        if preselected_spec_id:
            # Get the preselected specialist's information
            preselected_specialty = get_specialist_specialty(preselected_spec_id)
            if preselected_specialty and preselected_specialty in specialist_types:
                default_index = specialist_types.index(preselected_specialty)
                st.success(f"✨ Specialist preselected from Specialists page!")
            else:
                default_index = 0
        else:
            default_index = 0
            
        selected_specialist_type = st.selectbox("Choose Specialist Type", specialist_types, index=default_index)
    else:
        st.error("No specialist types found. Please check your BigQuery connection.")
        st.stop()
except Exception as e:
    st.error(f"Error loading specialist types: {str(e)}")
    st.stop()

# Step 3: User selects specific specialist
if selected_specialist_type:
    try:
        specialists_of_type = get_specialists_by_type(selected_specialist_type)
        if specialists_of_type:
            # Check if there's a preselected specialist that matches the selected type
            default_specialist_index = 0
            if preselected_spec_id:
                preselected_specialist = get_specialist_by_id(preselected_spec_id)
                if preselected_specialist and preselected_specialist["MedicalSpecialty"] == selected_specialist_type:
                    # Find the index of the preselected specialist
                    for i, spec in enumerate(specialists_of_type):
                        if spec["SpecialistID"] == preselected_spec_id:
                            default_specialist_index = i
                            st.info(f"🎯 Pre-selected: {preselected_specialist['FirstName']} {preselected_specialist['LastName']}")
                            break
            
            selected_specialist_display = st.selectbox(
                f"Choose a {selected_specialist_type}",
                [specialist["Display"] for specialist in specialists_of_type],
                index=default_specialist_index
            )
            # Get the selected specialist details
            selected_specialist = next(s for s in specialists_of_type if s["Display"] == selected_specialist_display)
            selected_specialist_id = selected_specialist["SpecialistID"]
            
            # Clear the preselection after use
            if preselected_spec_id and selected_specialist_id == preselected_spec_id:
                st.session_state.pop("preselect_spec_id", None)
        else:
            st.error(f"No {selected_specialist_type} specialists found.")
            selected_specialist = None
            selected_specialist_id = None
    except Exception as e:
        st.error(f"Error loading specialists: {str(e)}")
        selected_specialist = None
        selected_specialist_id = None
else:
    selected_specialist = None
    selected_specialist_id = None

# Step 4: User selects date (disable past dates)
st.markdown("""
<div class="booking-step">
    <div class="step-title">
        <span class="step-number">4</span>
        📅 Choose Your Preferred Date
    </div>
</div>
""", unsafe_allow_html=True)

selected_date = st.date_input("Select Date", min_value=date.today())

# Step 5: User selects time slot (dynamically filtered based on individual specialist and date)
st.markdown("""
<div class="booking-step">
    <div class="step-title">
        <span class="step-number">5</span>
        ⏰ Select Your Preferred Time
    </div>
</div>
""", unsafe_allow_html=True)

if selected_specialist_id and selected_date:
    try:
        available_time_slots = get_available_time_slots_for_specialist(selected_specialist_id, selected_date)
        if available_time_slots:
            selected_time_slot = st.selectbox("Select Available Time Slot", available_time_slots)
            st.markdown(f"""
            <div class="info-card">
                <p style="margin: 0; color: #4facfe; font-weight: bold;">
                    ✅ Showing {len(available_time_slots)} available time slots for {selected_specialist['FirstName']} {selected_specialist['LastName']} on {selected_date}
                </p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown(f"""
            <div class="warning-card">
                <h4>❌ No Available Time Slots</h4>
                <p>No available time slots for {selected_specialist['FirstName']} {selected_specialist['LastName']} on {selected_date}.</p>
                <p>Please select a different date or specialist.</p>
            </div>
            """, unsafe_allow_html=True)
            selected_time_slot = None
    except Exception as e:
        st.error(f"Error loading time slots: {str(e)}")
        selected_time_slot = None
else:
    # Show all time slots if no specialist or date is selected yet
    all_time_slots = get_all_time_slots()
    selected_time_slot = st.selectbox("Select Time Slot", all_time_slots, disabled=True)
    if not selected_specialist_type:
        st.markdown("""
        <div class="info-card">
            <p style="margin: 0; color: #4facfe; font-weight: bold;">
                ℹ️ Please select a specialist type first to see available time slots.
            </p>
        </div>
        """, unsafe_allow_html=True)
    elif not selected_specialist_id:
        st.markdown("""
        <div class="info-card">
            <p style="margin: 0; color: #4facfe; font-weight: bold;">
                ℹ️ Please select a specific specialist to see available time slots.
            </p>
        </div>
        """, unsafe_allow_html=True)
    elif not selected_date:
        st.markdown("""
        <div class="info-card">
            <p style="margin: 0; color: #4facfe; font-weight: bold;">
                ℹ️ Please select a date to see available time slots.
            </p>
        </div>
        """, unsafe_allow_html=True)

# Step 6: Booking confirmation
if selected_specialist_id and selected_date and selected_time_slot and first_name and last_name and contact:
    st.markdown("""
    <div class="booking-step">
        <div class="step-title">
            <span class="step-number">6</span>
            ✅ Booking Confirmation
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # Check booking limit first
    if contact and cell_number:
        current_bookings = check_booking_limit(contact, cell_number)
        
        if current_bookings >= 3:
            st.markdown("""
            <div class="warning-card">
                <h3>🚫 Booking Limit Reached!</h3>
                <p>You already have 3 active bookings. The maximum allowed is 3 bookings per person.</p>
            </div>
            """, unsafe_allow_html=True)
            
            # Show existing bookings
            st.markdown("""
            <div class="booking-summary">
                <h3>📋 Your Existing Bookings</h3>
            </div>
            """, unsafe_allow_html=True)
            
            existing_bookings = get_existing_bookings(contact, cell_number)
            if existing_bookings:
                for i, booking in enumerate(existing_bookings, 1):
                    with st.expander(f"Booking {i}: {booking['Doctor']} - {booking['Specialty']}"):
                        st.write(f"**Doctor:** {booking['Doctor']}")
                        st.write(f"**Specialty:** {booking['Specialty']}")
                        st.write(f"**Date:** {booking['Date']}")
                        st.write(f"**Time:** {booking['Time']}")
                        st.write(f"**Amount:** R{booking['Amount']}")
                        st.write(f"**Booking ID:** {booking['BookingID']}")
            
            st.markdown("""
            <div class="info-card">
                <p style="margin: 0; color: #4facfe; font-weight: bold;">
                    💡 To make a new booking, please contact our admin to cancel one of your existing bookings.
                </p>
            </div>
            """, unsafe_allow_html=True)
            st.stop()  # Stop execution here if limit is reached
        
        elif current_bookings > 0:
            st.markdown(f"""
            <div class="info-card">
                <p style="margin: 0; color: #4facfe; font-weight: bold;">
                    ℹ️ You currently have {current_bookings} booking(s). You can make {3 - current_bookings} more booking(s).
                </p>
            </div>
            """, unsafe_allow_html=True)
    
    # Display booking summary
    st.markdown("""
    <div class="booking-summary">
        <h3 style="text-align: center; color: #333; margin-bottom: 1.5rem;">📋 Booking Summary</h3>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div style="background: rgba(79, 172, 254, 0.1); padding: 1.5rem; border-radius: 10px; margin-bottom: 1rem;">
            <h4 style="color: #4facfe; margin-bottom: 1rem;">👤 Your Information</h4>
        </div>
        """, unsafe_allow_html=True)
        st.write(f"**Name:** {first_name} {last_name}")
        st.write(f"**Email:** {contact}")
        st.write(f"**Phone:** {cell_number}")
    
    with col2:
        st.markdown("""
        <div style="background: rgba(79, 172, 254, 0.1); padding: 1.5rem; border-radius: 10px; margin-bottom: 1rem;">
            <h4 style="color: #4facfe; margin-bottom: 1rem;">👨‍⚕️ Appointment Details</h4>
        </div>
        """, unsafe_allow_html=True)
        st.write(f"**Specialist:** {selected_specialist['FirstName']} {selected_specialist['LastName']}")
        st.write(f"**Specialty:** {selected_specialist_type}")
        st.write(f"**Rating:** {selected_specialist['Rating']} stars")
        st.write(f"**Date:** {selected_date}")
        st.write(f"**Time:** {selected_time_slot}")
    
    # Confirm selection
    if st.button("🎯 Confirm Booking", type="primary"):
        with st.spinner("Processing your booking..."):
            try:
                # Check if client already exists
                client_id = check_client_exists(first_name, last_name, contact)
                
                if client_id:
                    st.info(f"Welcome back! Using existing client record (ID: {client_id})")
                else:
                    # If client does not exist, get the next unique ClientID
                    client_id = get_next_id("ClientsTable", "ClientID")
                    st.info(f"Creating new client record (ID: {client_id})")
                    
                    # Insert the client data into ClientsTable
                    client_data = {
                        "ClientID": client_id,
                        "FirstName": first_name,
                        "LastName": last_name,
                        "ClientContact": contact,
                        "ClientCellNumber": cell_number
                    }
                    
                    if insert_data_to_bigquery("bia712-470518.MedicalFacilityBookingSystem.ClientsTable", client_data):
                        st.success("Client information saved successfully!")
                    else:
                        st.error("Failed to save client information.")
                        st.stop()

                # Get the DateKey (or create if it doesn't exist)
                date_key = get_date_key(selected_date)
                
                # Insert the date data if it's a new date key
                if date_key == selected_date.strftime("%Y%m%d"):
                    date_data = {
                        "DateKey": date_key,
                        "Year": selected_date.year,
                        "Month": selected_date.month,
                        "Day": selected_date.day,
                        "Weekday": selected_date.strftime("%A")
                    }

                    if insert_data_to_bigquery("bia712-470518.MedicalFacilityBookingSystem.DatesTable", date_data):
                        st.success("Date information saved successfully!")
                    else:
                        st.error("Failed to save date information.")
                        st.stop()
                
                # Generate a random booking amount
                booking_amount = random.randint(300, 1000)
                
                # Get TimeSlotID based on StartTime
                time_slot_query = f"""
                SELECT TimeSlotID FROM `bia712-470518.MedicalFacilityBookingSystem.TimeslotsTable`
                WHERE StartTime = '{selected_time_slot}'
                """
                query_job = client.query(time_slot_query)
                result = query_job.result()
                time_slot_id = None
                for row in result:
                    time_slot_id = row["TimeSlotID"]
                
                if time_slot_id is None:
                    st.error("Could not find TimeSlotID for the selected time slot.")
                    st.stop()
                
                # Create booking record
                booking_id = get_next_id("BookingsTable", "BookingID")
                booking_data = {
                    "BookingID": booking_id,
                    "ClientID": client_id,
                    "SpecialistID": selected_specialist["SpecialistID"],
                    "DateKey": date_key,
                    "TimeSlotID": time_slot_id,
                    "BookingAmount": booking_amount
                }
                
                if insert_data_to_bigquery("bia712-470518.MedicalFacilityBookingSystem.BookingsTable", booking_data):
                    st.balloons()
                    
                    # Display final booking summary
                    st.markdown("""
                    <div class="success-card">
                        <h2>🎉 Booking Confirmed Successfully!</h2>
                        <p>Your appointment has been scheduled. You will receive a confirmation shortly.</p>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    st.markdown("""
                    <div class="confirmation-card">
                        <h3 style="text-align: center; margin-bottom: 1.5rem;">📋 Your Booking Details</h3>
                    </div>
                    """, unsafe_allow_html=True)
                    
                    col1, col2 = st.columns(2)
                    with col1:
                        st.write(f"**Booking ID:** {booking_id}")
                        st.write(f"**Patient:** {first_name} {last_name}")
                        st.write(f"**Amount:** R{booking_amount}")
                    
                    with col2:
                        st.write(f"**Doctor:** {selected_specialist['FirstName']} {selected_specialist['LastName']}")
                        st.write(f"**Specialty:** {selected_specialist_type}")
                        st.write(f"**Date & Time:** {selected_date} at {selected_time_slot}")
                else:
                    st.error("Failed to save booking information.")
            
            except Exception as e:
                st.error(f"Error processing booking: {str(e)}")

elif first_name and last_name and contact and selected_specialist_id and selected_date:
    st.markdown("""
    <div class="info-card">
        <p style="margin: 0; color: #4facfe; font-weight: bold;">
            ⏰ Please select a time slot to proceed with booking.
        </p>
    </div>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
    <div class="info-card">
        <p style="margin: 0; color: #4facfe; font-weight: bold;">
            📝 Please complete all fields above to proceed with booking.
        </p>
    </div>
    """, unsafe_allow_html=True)