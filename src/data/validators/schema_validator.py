import json
from jsonschema import validate, ValidationError

def validate_record(record: dict, schema_path: str) -> bool:
    with open(schema_path) as f:
        schema = json.load(f)
    try:
        validate(record, schema)
        return True
    except ValidationError:
        return False
