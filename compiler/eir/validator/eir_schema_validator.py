import json

from jsonschema import validate
from jsonschema.exceptions import ValidationError


class EIRSchemaValidator:

    def __init__(self, schema_file):

        with open(schema_file, "r", encoding="utf-8") as f:

            self.schema = json.load(f)

    def validate_file(self, eir_file):

        with open(eir_file, "r", encoding="utf-8") as f:

            data = json.load(f)

        try:

            validate(instance=data, schema=self.schema)

            return {"success": True, "message": "EIR validation PASS"}

        except ValidationError as e:

            return {"success": False, "message": str(e)}
