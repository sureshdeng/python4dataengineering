from models import LogRecord
from components import CSVReader, RowValidator, Transformer, JSONWriter, ConsoleReporter

class LogPipeline:
    def __init__(
            self,
            reader: CSVReader,
            validator: RowValidator,
            transformer: Transformer,
            writer: JSONWriter,
            reporter: ConsoleReporter,
            ):
        self.reader = reader
        self.validator = validator
        self.transformer = transformer
        self.writer = writer
        self.reporter = reporter

    def run(self) -> None:
        rows = self.reader.read()
        valid, invalid = self.validator.validate(rows)
        self.reporter.report(valid, invalid)
        
        #stats onv alid records
        print("\nLevels:", self.transformer.stats(valid))

        #Only ERROR records get written to their own file too
        errors = self.transformer.filter_by_level(valid, "ERROR")
        print(f"ERROR records: { len(errors)}")

        # persist
        self.writer.write_valid(valid)
        self.writer.write_invalid(invalid)
        print("\nWrote valid.jsonl and invalid.json.")

