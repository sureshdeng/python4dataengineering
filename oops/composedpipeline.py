class Reader:
    def read(self) -> list[dict]:
        raise NotImplementedError

class CSVReacer(Reader):
    def __init__(self, path: str):
        self.path = path

    def read(self) -> list[dict]:
        import csv
        with open(self.path) as f:
            return list(csv.DictReader(f))

class Transformer:
    def transform(self, rows: list[dict] -> list[dict]:
        return [r for r in rows if r.get("level") == "ERROR"]


class Writer:
    def __init__(self, path: str):
        self.path = path

    def write(self, rows: list[dict]) -> None:
        import json
        with open(self.path, "w") as f:
            for r in rows:
                f.write(json.dumps(r) + "\n")

class Pipeline:
    def __init__(self,reader: Reader, transformer: Transformer, writer: Writer):
        self.reader = reader
        self.transformer = transformer
        self.writer = writer

    def run(self) -> None:
        rows = self.reader.read()
        rows = self.transformer.transform(rows)
        self.writer.write(rows)


Pipeline(CSVReader("logs.csv"), Transformer(), Writer("errors.jsonl")).run()
