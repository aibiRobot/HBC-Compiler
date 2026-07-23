class SemanticNode:

    def __init__(self, name, semantic_type, layer=None):

        self.name = name

        self.semantic_type = semantic_type

        # 对应原始HBC Layer

        self.layer = layer

        self.children = []

        self.parent = None

    def add_child(self, node):

        node.parent = self

        self.children.append(node)
