from compiler.parser.bodymovin_parser import BodymovinParser

from compiler.analyzer.semantic_analyzer import SemanticAnalyzer

from compiler.analyzer.render_order_generator import RenderOrderGenerator

parser = BodymovinParser()


project = parser.parse("examples/eye_blink.json")


analyzer = SemanticAnalyzer()

project = analyzer.analyze(project)


generator = RenderOrderGenerator()


layers = generator.generate(project)


for layer in layers:

    print(layer.render_order, layer.semantic)
