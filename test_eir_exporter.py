from compiler.eir.converter import SemanticToEIRConverter
from compiler.eir.exporter import EIRExporter

from compiler.model.semantic_node import SemanticNode


class TestLayer:

    def __init__(self, cx, cy, diameter):

        self.shape = {"type": "ellipse", "cx": cx, "cy": cy, "diameter": diameter}


# ==========================
# Semantic Tree
# ==========================

root = SemanticNode("CTRL_EYE", "EYE_CONTROLLER")


# Eye White

white = SemanticNode("EYE_WHITE", "EYE_WHITE", TestLayer(180, 180, 300))


# Pupil

pupil = SemanticNode("EYE_PUPIL", "PUPIL", TestLayer(180, 180, 180))


# Glint

glint = SemanticNode("EYE_GLINT", "GLINT", TestLayer(140, 140, 40))


# 加入 Semantic Tree

root.add_child(white)

root.add_child(pupil)

root.add_child(glint)


# ==========================
# Semantic Tree -> EIR
# ==========================

converter = SemanticToEIRConverter()


eir_project = converter.convert(root)


# ==========================
# Export EIR JSON
# ==========================

exporter = EIRExporter()


exporter.export(eir_project, "eye.eir.json")


print("===================")

print("EIR export finished.")

print("===================")

print("Output: eye.eir.json")
