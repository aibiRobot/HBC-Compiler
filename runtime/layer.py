"""
HBC Runtime Layer Node

Version:
    HBC v0.2.8.7


Runtime layer hierarchy node

"""

from transform.matrix import Matrix2D


class LayerNode:

    def __init__(self, layer_id, parent_id=None):

        self.layer_id = layer_id

        self.parent_id = parent_id

        self.children = []

        #
        # Local transform
        #

        self.local_matrix = Matrix2D()

        #
        # World transform
        #

        self.world_matrix = Matrix2D()

    def add_child(self, child):

        self.children.append(child)

    def __repr__(self):

        return "LayerNode(" f"id={self.layer_id}, " f"parent={self.parent_id}, " f"children={len(self.children)}" ")"
