class CSVLoader:
    def load(self, path: str) -> list[dict]:
        import csv
        with open(path) as f:
            return list(csv.DictReader(f))


class  LogPipeline:
    def  __init__(self, loader: CSVLoader):
        self.loader  = loader

    def run(self, path: str) -> list[dict]:
        rows = self.loader.load(path) # delegate to the loader
        return [r for r in rows if r["level"] == "ERROR"]

pipeline = LogPipeline(CSVLoader())
errors = pipeline.run("logs.csv")
