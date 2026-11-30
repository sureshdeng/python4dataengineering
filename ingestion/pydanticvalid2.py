from pydantic import BaseModel
from tabmodel import import_file
import pandas as pd


class User(BaseModel):
    id: int 
    name: str
    age: int | None = None


result = import_file("users.csv", schema=User)
print(f"valid: {len(result.valid_rows)}")
for err in result.errors:
    print(f"Row {err.row_number} field { err.field}: {err.message}")

