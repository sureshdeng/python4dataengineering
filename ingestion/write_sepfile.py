import pandas as pd
pd.DattaFrame([u.model_dump() for u in valid]).to_csv("users.valid.csv", index=False)

pd.DataFrame(invalid).to_csv("users.invalid.csv", index=False)
