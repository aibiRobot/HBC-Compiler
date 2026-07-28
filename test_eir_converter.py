from compiler.eir.converter import SemanticToEIRConverter
from compiler.model.semantic_node import SemanticNode


class TestLayer:

    def __init__(self, cx, cy, diameter):

        self.shape = {"type": "ellipse", "cx": cx, "cy": cy, "diameter": diameter}


root = SemanticNode("CTRL_EYE", "EYE_CONTROLLER")


white = SemanticNode("EYE_WHITE", "EYE_WHITE", TestLayer(180, 180, 300))


pupil = SemanticNode("EYE_PUPIL", "PUPIL", TestLayer(180, 180, 180))


glint = SemanticNode("EYE_GLINT", "GLINT", TestLayer(140, 140, 40))


root.add_child(white)

root.add_child(pupil)

root.add_child(glint)


converter = SemanticToEIRConverter()


eir_project = converter.convert(root)


for node in eir_project.nodes:

    print(node.id)

    print(node.type)

    print(node.geometry)

    print("----------------")
