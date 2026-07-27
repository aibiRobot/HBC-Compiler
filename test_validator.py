from compiler.parser.bodymovin_parser import BodymovinParser

from compiler.analyzer.semantic_analyzer import SemanticAnalyzer

from compiler.validator.validator import HBCValidator

parser = BodymovinParser()


project = parser.parse("examples/eye_blink.json")


analyzer = SemanticAnalyzer()

project = analyzer.analyze(project)


validator = HBCValidator()


result = validator.validate(project)


for msg in result.messages:

    print(msg.level, msg.message)

for layer in project.layers:

    print(layer.name, layer.semantic, layer.render_order)
