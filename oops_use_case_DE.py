"""Use Case: Daily Sales Data Ingestion Pipeline
Scenario (very realistic):
Daily CSV files land in S3 / ADLS
We need to:
Read data
Validate schema & nulls
Transform data
Load into Data Warehouse (Redshift / BigQuery / Snowflake)"""

class SalesDataPipeline:
    
    def __init__(self, file_path, batch_date):
        self.file_path = file_path
        self.batch_date = batch_date
        self.data = None

#----------------------------Read_file------------------------------------
  
    def read_data(self):
        print(f"Reading data from {self.file_path}")
        
        # Simulating CSV read
        self.data = [
            {"order_id": 1, "amount": 100},
            {"order_id": 2, "amount": 200}
        ]

#-----------------------------------------Validate Data------------------------
    def validate_data(self):
        print("Validating data...")
        
        for row in self.data:
            if row["amount"] is None:
                raise ValueError("Amount cannot be null")


#-----------------------------------------Transform Data-------------------------

    def transform_data(self):
        print("Transforming data...")
        
        for row in self.data:
            row["amount"] = row["amount"] * 1.18  # GST applied


#------------------------------------------Load Data-------------------------------

    def load_data(self):
        print(f"Loading data for batch date {self.batch_date}")
        print("Data loaded successfully into warehouse")


#------------------------------------------Create Object (Actual Run)-------------

pipeline = SalesDataPipeline(
    file_path="s3://sales-bucket/daily_sales.csv",
    batch_date="2026-02-01"
)

pipeline.read_data()
pipeline.validate_data()
pipeline.transform_data()
pipeline.load_data()


#--------------------------------------------Complete code-------------------------see task 2
