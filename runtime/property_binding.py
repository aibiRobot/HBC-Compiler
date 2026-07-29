"""
HBC Runtime Layer Property Binding

Version:
    HBC v0.2.8.7.3


Bind animation track property
to runtime layer object


"""


class LayerPropertyBinding:

    def __init__(self, layer, property_name):

        #
        # Runtime LayerNode
        #

        self.layer = layer

        #
        # Animated property
        #

        self.property = property_name

    def apply(self, value):
        """
        Apply animation value
        to layer property

        """

        if self.property == "position":

            self.layer.position = value

        elif self.property == "scale":

            self.layer.scale = value

        elif self.property == "rotation":

            self.layer.rotation = value

        elif self.property == "opacity":

            self.layer.opacity = value

    def __repr__(self):

        return "LayerPropertyBinding(" f"layer={self.layer.uuid}, " f"property={self.property}" ")"


class LayerPropertyBindingManager:

    def __init__(self, layer_binding):

        self.layer_binding = layer_binding

        self.bindings = []

    def build(self, tracks):

        for track in tracks:

            layer = self.layer_binding.get(track.layer_id)

            if layer is None:

                continue

            binding = LayerPropertyBinding(layer, track.property)

            self.bindings.append(binding)

        return self.bindings
