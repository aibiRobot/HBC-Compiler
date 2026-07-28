from compiler.eir.converter import SemanticToEIRConverter
from compiler.eir.exporter import EIRExporter

from compiler.model.semantic_node import SemanticNode


class TestLayer:

    def __init__(self, cx, cy, diameter):

        self.shape = {"type": "ellipse", "cx": cx, "cy": cy, "diameter": diameter}


root = SemanticNode("CTRL_EYE", "EYE_CONTROLLER")


white = SemanticNode("EYE_WHITE", "EYE_WHITE", TestLayer(180, 180, 300))


root.add_child(white)


converter = SemanticToEIRConverter()


eir_project = converter.convert(root)


exporter = EIRExporter()


exporter.export(eir_project, "eye.eir.json")


print("EIR export finished.")
