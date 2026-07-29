"""
HBC Transform Resolver

Version:
    HBC v0.2.6.2


Resolve hierarchical transform.

Local Matrix:

Layer Transform


World Matrix:

Parent World Matrix
        *
Local Matrix


"""

from .matrix import Matrix2D


class TransformResolver:

    def __init__(self):

        self.world_matrices = {}

    # --------------------------------
    # Resolve Tree
    # --------------------------------

    def resolve(self, root):
        """
        Start resolving from root node
        """

        self._resolve_node(root, Matrix2D.identity())

        return self.world_matrices

    # --------------------------------
    # Recursive Resolve
    # --------------------------------

    def _resolve_node(self, node, parent_matrix):

        #
        # Local Transform
        #

        local_matrix = node.transform.local_matrix()

        #
        # World Transform
        #

        world_matrix = parent_matrix.multiply(local_matrix)

        #
        # Save
        #

        self.world_matrices[node.name] = world_matrix

        #
        # Children
        #

        for child in node.children:

            self._resolve_node(child, world_matrix)

    # --------------------------------
    # Query
    # --------------------------------

    def get_world_matrix(self, name):

        return self.world_matrices.get(name)
