class DataCleaner:
    def __init__(self, name:str):
        self.name = name
        self.rows_processed = 0

    def clean_data(self, row: dict) -> dict:
        self.rows_processed += 1
        return {k:v.strip() if isinstance(v,str) else v for k,v in row.items()}


datacleaner = DataCleaner("suresh")
datacleaner.clean_data({"name":"suresh  "})
print(datacleaner.rows_processed)

