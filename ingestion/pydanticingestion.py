import csv
from pydantic import BaseModel, ValidationError
from typing import Any
# defining the class

class User(BaseModel):
    id: int = Field(gt=0)                     # must be positive
    name: str = Field(min_length=1)
    age: int = Field(ge=0, le=150)   # read and validate fast


def  validate_csv(file_path: str):
    valid_rows = []
    invalid_rows = []

    with open(file_path, mode="r", encoding='utf-8-sig') as f:
        # use DictReader to automatically map headers to fields
        reader = csv.DictReader(f)
        for line_num, row in enumerate(reader, start=2): # 1 is for header
            try:
                user = User(**row)
                valid_rows.append(user)
            except ValidationError as e:
                # collect error informattion: row number, original data, detailed errors
                invalid_rows.append({
                    "line": line_num,
                    "date": row,
                    "errors": e.errors() # returns a list of sttructtured error details 
                    })
    return valid_rows, invalid_rows

valid, invalid = validate_csv("users.csv")

print(f"valid data: {valid}")
for data in valid:
    print(data)

print(f"Invalid data: {invalid}")
for indata in invalid:
    print(indata)    

import pandas as pd
pd.DattaFrame([u.model_dump() for u in valid]).to_csv("users.valid.csv", index=False)

pd.DataFrame(invalid).to_csv("users.invalid.csv", index=False)
