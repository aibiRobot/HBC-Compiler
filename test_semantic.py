from compiler.parser.bodymovin_parser import BodymovinParser

from compiler.analyzer.semantic_analyzer import SemanticAnalyzer

parser = BodymovinParser()


project = parser.parse("examples/eye_blink.json")


analyzer = SemanticAnalyzer()


project = analyzer.analyze(project)


for layer in project.layers:

    print(layer.name, "---->", layer.semantic, layer.render_order)
