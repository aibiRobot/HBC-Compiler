from compiler.model.semantic_node import SemanticNode


class SemanticTreeBuilder:

    def build(self, project):

        root = SemanticNode("EYE_SYSTEM", "ROOT")

        # for layer in project.layers:

        sorted_layers = sorted(project.layers, key=lambda x: x.render_order)

        for layer in sorted_layers:

            node = SemanticNode(layer.name, layer.semantic, layer)

            root.add_child(node)

        return root
