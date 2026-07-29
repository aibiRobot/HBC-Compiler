from compiler.eir.validator.eir_semantic_validator import EIRSemanticValidator

eir = {
    "nodes": [
        {"id": "EYE_WHITE", "type": "ELLIPSE", "render_order": 10, "geometry": {"cx": 180, "cy": 180, "radius": 150}},
        {"id": "EYE_WHITE", "type": "ELLIPSE", "render_order": 10, "geometry": {"cx": 180, "cy": 180, "radius": 150}},
    ]
}


validator = EIRSemanticValidator()


result = validator.validate(eir)


print(result)
