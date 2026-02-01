
#---------------------------------------------------------------Base Classs-(Parent)----------------------------------

class BasePipeline:
    """
    Parent class containing common ETL logic
    """

    def __init__(self, file_path, batch_date):
        self.file_path = file_path
        self.batch_date = batch_date
        self.data = None

    def read_data(self):
        raise NotImplementedError("Child class must implement read_data()")

    def validate_data(self):
        print("[VALIDATE] Validating data")

        if not self.data:
            raise ValueError("No data found")

        for row in self.data:
            if row["amount"] is None:
                raise ValueError("Amount cannot be null")

    def transform_data(self):
        print("[TRANSFORM] Applying business logic")

        for row in self.data:
            row["amount_with_tax"] = row["amount"] * 1.18

    def load_data(self):
        print(f"[LOAD] Loading data for {self.batch_date}")

        for row in self.data:
            print(row)

    def run_pipeline(self):
        print("----- PIPELINE STARTED -----")

        self.read_data()
        self.validate_data()
        self.transform_data()
        self.load_data()

        print("----- PIPELINE COMPLETED -----")



#---------------------------------------------Child class-1-(-CSV-)--------------------------------------------

class CSVPipeline(BasePipeline):

    def read_data(self):
        print(f"[READ - CSV] Reading CSV file from {self.file_path}")

        self.data = [
            {"order_id": 1, "amount": 100},
            {"order_id": 2, "amount": 200}
        ]


#--------------------------------------------Child - Class -2-(-JSON-)-------------------------------------------------


class JSONPipeline(BasePipeline):

    def read_data(self):
        print(f"[READ - JSON] Reading JSON file from {self.file_path}")

        self.data = [
            {"order_id": 10, "amount": 500},
            {"order_id": 11, "amount": 800}
        ]


#-------------------------------------------Object creation -----(Real Execution)---------------------------------------

csv_pipeline = CSVPipeline(
    file_path="s3://sales/csv/daily_sales.csv",
    batch_date="2026-02-01"
)

json_pipeline = JSONPipeline(
    file_path="s3://sales/json/daily_sales.json",
    batch_date="2026-02-01"
)

csv_pipeline.run_pipeline()
json_pipeline.run_pipeline()

#-------------------------------------------Code- Summary-------------------------------------

"""I use inheritance to avoid duplicating ETL logic.
A base pipeline contains common validation, transformation, and load logic.
Format-specific pipelines override only the read method, making the system scalable and maintainable"""
