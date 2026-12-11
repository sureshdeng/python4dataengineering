class Validator:
    def __init__(self, valid_levels: set[str]):
        self.valid_levels = valid_levels

    def is_valid(self, level: str) -> bool:
        return level in  self.valid_levels

    def validate_row(self, row:dict) -> bool:
        if not self.is_valid(row["level"]): #call another methooood via self
            return False
        return row["duration_ms"] >= 0

    
