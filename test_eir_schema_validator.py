from compiler.eir.validator.eir_schema_validator import EIRSchemaValidator

validator = EIRSchemaValidator("compiler/eir/schema/eir_schema_v0.1.json")


result = validator.validate_file("eye.eir.json")


print("===================")

print(result["success"])

print(result["message"])

print("===================")
