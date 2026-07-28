from compiler.eir.eir_node import EIRNode
from compiler.eir.eir_project import EIRProject
from compiler.eir.property_mapper import PropertyMapper


class SemanticToEIRConverter:

    def __init__(self):

        self.mapper = PropertyMapper()

    def convert(self, semantic_tree):

        project = EIRProject()

        self.convert_node(semantic_tree, project)

        return project

    def convert_node(self, node, project):

        eir_node = self.convert_single_node(node)

        if eir_node:

            project.nodes.append(eir_node)

        for child in node.children:

            self.convert_node(child, project)

    def convert_single_node(self, node):

        if node.semantic_type == "EYE_WHITE":

            return self.create_eye_white(node)

        elif node.semantic_type == "PUPIL":

            return self.create_pupil(node)

        elif node.semantic_type == "GLINT":

            return self.create_glint(node)

        else:

            return None

    def create_eye_white(self, node):

        eir = EIRNode()

        eir.id = node.name

        eir.type = "ELLIPSE"

        eir.geometry = self.mapper.map_geometry(node.layer)

        return eir

    def create_pupil(self, node):

        eir = EIRNode()

        eir.id = node.name

        eir.type = "ELLIPSE"

        eir.geometry = {"cx": 180, "cy": 180, "radius": 90}

        eir.style = {"fill": "000000"}

        eir.render_order = 20

        return eir

    def create_glint(self, node):

        eir = EIRNode()

        eir.id = node.name

        eir.type = "ELLIPSE"

        eir.geometry = {"cx": 140, "cy": 140, "radius": 20}

        eir.style = {"fill": "FFFFFF"}

        eir.render_order = 30

        return eir
