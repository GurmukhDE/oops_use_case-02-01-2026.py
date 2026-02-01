class SalesDataPipeline:
    """
    This class represents a complete ETL pipeline
    for daily sales data ingestion.
    """

    def __init__(self, file_path, batch_date):
        # Attributes (pipeline configuration)
        self.file_path = file_path
        self.batch_date = batch_date
        self.data = None

    def read_data(self):
        print(f"[READ] Reading data from {self.file_path}")

        # Simulating CSV read (in real life: Spark / Pandas)
        self.data = [
            {"order_id": 1, "amount": 100},
            {"order_id": 2, "amount": 200},
            {"order_id": 3, "amount": 300}
        ]

    def validate_data(self):
        print("[VALIDATE] Validating data")

        if not self.data:
            raise ValueError("No data found")

        for row in self.data:
            if row["amount"] is None:
                raise ValueError(f"Invalid amount for order_id {row['order_id']}")

    def transform_data(self):
        print("[TRANSFORM] Applying business transformations")

        GST_RATE = 1.18
        for row in self.data:
            row["amount_with_tax"] = row["amount"] * GST_RATE

    def load_data(self):
        print(f"[LOAD] Loading data for batch date {self.batch_date}")
        print("[LOAD] Data loaded successfully into Data Warehouse")

        for row in self.data:
            print(row)

    def run_pipeline(self):
        """
        Orchestrates the full pipeline execution
        """
        print("----- PIPELINE STARTED -----")

        self.read_data()
        self.validate_data()
        self.transform_data()
        self.load_data()

        print("----- PIPELINE COMPLETED -----")


# -------------------------------
# OBJECT CREATION (Pipeline Run)
# -------------------------------

pipeline = SalesDataPipeline(
    file_path="s3://sales-bucket/daily_sales.csv",
    batch_date="2026-02-01"
)

pipeline.run_pipeline()

#------------------------------------------Code-summary-------------------------------------

"""I created a SalesDataPipeline class representing an ETL pipeline.
The constructor stores configuration like file path and batch date.
Each ETL stage is a method, and run_pipeline() orchestrates the flow.
Each object of this class represents a single pipeline execution, which makes the design scalable, reusable, and easy to extend"""
