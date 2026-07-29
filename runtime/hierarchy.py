"""
HBC Runtime Layer Hierarchy

Version:
    HBC v0.2.8.7.2


UUID based layer tree

"""

from runtime.layer import LayerNode


class LayerTree:

    def __init__(self):

        #
        # UUID index
        #

        self.layers = {}

        #
        # Name index
        #
        # only for debug
        #

        self.names = {}

    def add_layer(self, uuid, name, parent_id=None):

        node = LayerNode(uuid, name, parent_id)

        self.layers[uuid] = node

        self.names[name] = uuid

        #
        # Attach parent
        #

        if parent_id is not None:

            parent = self.layers.get(parent_id)

            if parent:

                parent.add_child(node)

        return node

    def get(self, uuid):

        return self.layers.get(uuid)

    def find_name(self, name):

        uuid = self.names.get(name)

        if uuid is None:

            return None

        return self.get(uuid)

    def roots(self):

        result = []

        for layer in self.layers.values():

            if layer.parent_id is None:

                result.append(layer)

        return result
