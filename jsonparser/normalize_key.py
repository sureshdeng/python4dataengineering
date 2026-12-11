import re

def normalize_key(key: str) -> str:
    key = key.strip()
    key = re.sub(r"(?<=[a-z0-9])(?=[a-z])", "_", key)   # servicename → service_name
    key = re.sub(r"[\s\-]+", "_", key)                  # spaces/dashes → _
    return key.lower()                                  # service_name → service_name
print(normalize_key("servicename"))
print(normalize_key("service now"))
print(normalize_key("durationms"))

