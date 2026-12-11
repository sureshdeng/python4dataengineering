import re

def normalize_key(key: str) -> str:
    key = key.strip()
    key = re.sub(r"(?<=[a-z0-9])(?=[a-z])", "_", key)   # servicename → service_name
    key = re.sub(r"[\s\-]+", "_", key)                  # spaces/dashes → _
    return key.lower()                                  # service_name → service_name

KEY_ALIASES = {
        "message": "msg",
        "msg": "msg",
        "id": "id",
        "level": "level",
        "service":"service",
        "service_name":"service",
        "duration_ms":"duration_ms",
    }

CANONICAL_FIELDS = ["id", "level", "service", "msg", "duration_ms"]

def normalize_record(raw:dict) -> dict:
    normalized = {}
    for k, v in raw.items():
        nk = normalize_key(k)
        canonical = KEY_ALIASES.get(nk, nk)
        normalized[canonical] = v

    return {field: normalized.get(field) for field in CANONICAL_FIELDS}

print(normalize_record({"ServiceName":"auth", "Message":"x", "DurationMS":"120"}))

