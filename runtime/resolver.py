"""
HBC Runtime Transform Resolver

Version:
    HBC v0.2.8.4


Resolve animation properties
into Matrix2D


"""

import math


from runtime.transform import TransformState


from transform.matrix import Matrix2D


class TransformResolver:

    def __init__(self):

        self.state = TransformState()

    def resolve(self, properties):
        """
        properties:

        {
            "position":[x,y],

            "scale":[sx,sy],

            "rotation":deg

        }

        """

        if "position" in properties:

            self.state.position = properties["position"]

        if "scale" in properties:

            self.state.scale = properties["scale"]

        if "rotation" in properties:

            self.state.rotation = properties["rotation"]

        return self.build_matrix()

    def build_matrix(self):

        x, y = self.state.position

        sx, sy = self.state.scale

        angle = math.radians(self.state.rotation)

        cos_a = math.cos(angle)

        sin_a = math.sin(angle)

        matrix = Matrix2D()

        matrix.a = cos_a * sx

        matrix.b = sin_a * sx

        matrix.c = -sin_a * sy

        matrix.d = cos_a * sy

        matrix.tx = x

        matrix.ty = y

        return matrix
