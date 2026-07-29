"""
HBC Layer Transform Instance

Version:
    HBC v0.2.8.6.1


Per layer runtime transform storage


"""

from runtime.transform import TransformState


from runtime.resolver import TransformResolver


class LayerTransformInstance:

    def __init__(self, layer_id):

        self.layer_id = layer_id

        #
        # Each layer owns
        # independent state
        #

        self.state = TransformState()

        self.resolver = TransformResolver()

        self.matrix = None

        self.properties = {}

    def update(self, properties):

        self.properties.update(properties)

        self.matrix = self.resolver.resolve(properties)

        self.state = self.resolver.state

        return self.matrix

    def get_matrix(self):

        return self.matrix

    def __repr__(self):

        return "LayerTransformInstance(" f"id={self.layer_id}, " f"state={self.state}" ")"
