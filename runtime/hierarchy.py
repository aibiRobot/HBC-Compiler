"""
HBC Runtime Layer Hierarchy

Version:
    HBC v0.2.8.7


Layer tree management


"""

from runtime.layer import LayerNode


class LayerTree:

    def __init__(self):

        self.layers = {}

    def add_layer(self, layer_id, parent_id=None):

        node = LayerNode(layer_id, parent_id)

        self.layers[layer_id] = node

        #
        # attach parent
        #

        if parent_id:

            parent = self.layers.get(parent_id)

            if parent:

                parent.add_child(node)

        return node

    def get(self, layer_id):

        return self.layers.get(layer_id)

    def roots(self):

        result = []

        for layer in self.layers.values():

            if layer.parent_id is None:

                result.append(layer)

        return result
