"""
HBC Runtime Transform State

Version:
    HBC v0.2.8.4


Runtime transform data


"""


class TransformState:

    def __init__(self):

        self.position = [0.0, 0.0]

        self.scale = [1.0, 1.0]

        self.rotation = 0.0

        self.opacity = 1.0

    def __repr__(self):

        return "TransformState(" f"pos={self.position}, " f"scale={self.scale}, " f"rotation={self.rotation}" ")"
