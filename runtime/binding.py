"""
HBC Runtime Layer UUID Binding

Version:
    HBC v0.2.8.7.2

"""


class LayerBinding:

    def __init__(self):

        self.bindings = {}

    def bind(self, layer_id, layer):

        self.bindings[layer_id] = layer

    def get(self, layer_id):

        return self.bindings.get(layer_id)

    def __repr__(self):

        return "LayerBinding(" f"count={len(self.bindings)}" ")"


class LayerBindingManager:

    def __init__(self, layer_tree):

        self.layer_tree = layer_tree

        self.binding = LayerBinding()

    def build(self, tracks):

        for track in tracks:

            layer_id = track.layer_id

            layer = self.layer_tree.get(layer_id)

            if layer:

                self.binding.bind(layer_id, layer)

        return self.binding

    def resolve(self, layer_id):

        return self.binding.get(layer_id)
