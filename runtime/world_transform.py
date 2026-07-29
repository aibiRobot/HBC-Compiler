"""
HBC World Transform Resolver

Version:
    HBC v0.2.8.7


Resolve parent-child matrix


"""


class WorldTransformResolver:

    def resolve(self, node, parent_matrix=None):

        if parent_matrix:

            node.world_matrix = parent_matrix * node.local_matrix

        else:

            node.world_matrix = node.local_matrix

        for child in node.children:

            self.resolve(child, node.world_matrix)

        return node.world_matrix
