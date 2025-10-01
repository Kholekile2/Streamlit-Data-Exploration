import os
from google.cloud import bigquery

# Set up the path to the service account key file
key_path = r"c:\Work\Streamlit_Project2\Medical Proffesionals\bia712-470518-356a57810dfd.json"
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = key_path

# Initialize BigQuery client
client = bigquery.Client(project="bia712-470518")

print("Testing BigQuery queries...")

try:
    # Test 1: Get specialist types
    query1 = """
    SELECT DISTINCT MedicalSpecialty FROM `bia712-470518.MedicalFacilityBookingSystem.SpecialistsTable`
    """
    result1 = client.query(query1).result()
    specialist_types = [row["MedicalSpecialty"] for row in result1]
    print(f"✓ Specialist types: {specialist_types}")
    
    # Test 2: Get time slots
    query2 = """
    SELECT DISTINCT StartTime FROM `bia712-470518.MedicalFacilityBookingSystem.TimeslotsTable`
    ORDER BY StartTime
    """
    result2 = client.query(query2).result()
    time_slots = [row["StartTime"] for row in result2]
    print(f"✓ Time slots: {time_slots}")
    
    # Test 3: Count records in each table
    tables = ["SpecialistsTable", "ClientsTable", "BookingsTable", "DatesTable", "TimeslotsTable"]
    for table in tables:
        query = f"SELECT COUNT(*) as count FROM `bia712-470518.MedicalFacilityBookingSystem.{table}`"
        result = client.query(query).result()
        count = list(result)[0]["count"]
        print(f"✓ {table}: {count} records")
    
    print("\n✅ All BigQuery tests passed! Your connection is working correctly.")
    
except Exception as e:
    print(f"❌ Error: {str(e)}")
    print("Please check your BigQuery setup and credentials.")