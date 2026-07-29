"""
HBC Runtime Transform State

Version:
    HBC v0.2.8.6

Multi property transform state

"""


class TransformState:

    def __init__(self):

        self.position = [0.0, 0.0]

        self.anchor = [0.0, 0.0]

        self.scale = [1.0, 1.0]

        self.rotation = 0.0

        self.opacity = 1.0

    def set_property(self, name, value):

        if name == "position":

            self.position = value

        elif name == "anchor":

            self.anchor = value

        elif name == "scale":

            self.scale = value

        elif name == "rotation":

            self.rotation = value

        elif name == "opacity":

            self.opacity = value

    def __repr__(self):

        return (
            "TransformState("
            f"position={self.position}, "
            f"scale={self.scale}, "
            f"rotation={self.rotation}, "
            f"opacity={self.opacity}"
            ")"
        )
