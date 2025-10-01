import os
from google.cloud import bigquery

# Set up the path to the service account key file
key_path = r"c:\Work\Streamlit_Project2\Medical Proffesionals\bia712-470518-356a57810dfd.json"
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = key_path

# Initialize BigQuery client
client = bigquery.Client(project="bia712-470518")

print("=== BigQuery Project Information ===")
print(f"Project ID: {client.project}")

print("\n=== Available Datasets ===")
datasets = list(client.list_datasets())
for dataset in datasets:
    print(f"Dataset: {dataset.dataset_id}")
    
    # List tables in each dataset
    dataset_ref = client.dataset(dataset.dataset_id)
    tables = list(client.list_tables(dataset_ref))
    
    if tables:
        print(f"  Tables in {dataset.dataset_id}:")
        for table in tables:
            print(f"    - {table.table_id}")
            
            # Get table schema
            table_ref = dataset_ref.table(table.table_id)
            table_obj = client.get_table(table_ref)
            print(f"      Columns: {[field.name for field in table_obj.schema]}")
    else:
        print(f"  No tables found in {dataset.dataset_id}")
    print()

print("=== Connection Test Complete ===")