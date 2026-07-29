"""
HBC Transform System

Version:
    HBC v0.2.6-alpha1

Description:

Represent AE Transform semantics.

AE:

Transform
|
|-- Anchor Point
|-- Position
|-- Scale
|-- Rotation
|-- Opacity


Converted into HBC Transform Model.

"""


from .matrix import Matrix2D



class HBCTransform:


    def __init__(self):


        # Anchor Point
        self.anchor = [
            0.0,
            0.0
        ]


        # Position
        self.position = [
            0.0,
            0.0
        ]


        # Scale

        # AE:
        # 100% = 1.0

        self.scale = [
            1.0,
            1.0
        ]


        # Rotation degree

        self.rotation = 0.0


        # Opacity

        0~1

        self.opacity = 1.0



    # ---------------------------------
    # Matrix Generation
    # ---------------------------------

    def local_matrix(self):

        """
        Generate local transform matrix


        Order:

        Anchor
            |
        Scale
            |
        Rotation
            |
        Position


        """

        matrix = Matrix2D.identity()


        # move anchor

        matrix = matrix.multiply(
            Matrix2D.translation(
                -self.anchor[0],
                -self.anchor[1]
            )
        )


        # scale

        matrix = matrix.multiply(
            Matrix2D.scale(
                self.scale[0],
                self.scale[1]
            )
        )


        # rotation

        matrix = matrix.multiply(
            Matrix2D.rotation(
                self.rotation
            )
        )


        # position

        matrix = matrix.multiply(
            Matrix2D.translation(
                self.position[0],
                self.position[1]
            )
        )


        return matrix



    # ---------------------------------
    # Update helpers
    # ---------------------------------

    def set_position(
        self,
        x,
        y
    ):

        self.position=[
            x,
            y
        ]



    def set_scale(
        self,
        sx,
        sy
    ):

        self.scale=[
            sx,
            sy
        ]



    def set_rotation(
        self,
        angle
    ):

        self.rotation = angle



    def set_anchor(
        self,
        x,
        y
    ):

        self.anchor=[
            x,
            y
        ]



    # ---------------------------------
    # Serialization
    # ---------------------------------

    def to_dict(self):

        return {

            "anchor":
                self.anchor,

            "position":
                self.position,

            "scale":
                self.scale,

            "rotation":
                self.rotation,

            "opacity":
                self.opacity
        }



    def __repr__(self):

        return (
            "HBCTransform("
            f"position={self.position}, "
            f"scale={self.scale}, "
            f"rotation={self.rotation}, "
            f"opacity={self.opacity}"
            ")"
        )