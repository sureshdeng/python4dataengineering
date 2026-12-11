from components import CSVReader, RowValidator, Transformer, JSONWriter, ConsoleReporter
from pipeline import LogPipeline

if __name__ == "__main__":
    pipeline = LogPipeline(
            reader = CSVReader("data/logs.csv"),
            validator = RowValidator(),
            transformer=Transformer(),
            writer = JSONWriter("output/valid.jsonl"),
            reporter=ConsoleReporter(),
            )
    pipeline.run()
