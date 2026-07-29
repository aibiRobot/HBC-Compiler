"""
HBC Transform System
Matrix2D Implementation

Version:
    HBC v0.2.6-alpha1

Description:
    2D Affine Transformation Matrix

Matrix format:

| a  c  tx |
| b  d  ty |
| 0  0  1  |

x' = a*x + c*y + tx
y' = b*x + d*y + ty

"""

import math


class Matrix2D:
    """
    2D Affine Matrix

    Used for:
        - Position
        - Rotation
        - Scale
        - Parent Transform inheritance
    """

    def __init__(self, a=1.0, b=0.0, c=0.0, d=1.0, tx=0.0, ty=0.0):

        self.a = a
        self.b = b
        self.c = c
        self.d = d
        self.tx = tx
        self.ty = ty

    # -------------------------
    # Factory Methods
    # -------------------------

    @staticmethod
    def identity():
        """
        Identity Matrix
        """

        return Matrix2D()

    @staticmethod
    def translation(x, y):
        """
        Create translation matrix
        """

        return Matrix2D(1, 0, 0, 1, x, y)

    @staticmethod
    def scale(sx, sy):
        """
        Create scale matrix
        """

        return Matrix2D(sx, 0, 0, sy, 0, 0)

    @staticmethod
    def rotation(angle):
        """
        Create rotation matrix

        angle:
            degree
        """

        rad = math.radians(angle)

        cos_v = math.cos(rad)
        sin_v = math.sin(rad)

        return Matrix2D(cos_v, sin_v, -sin_v, cos_v, 0, 0)

    # -------------------------
    # Matrix Operations
    # -------------------------

    def multiply(self, other):
        """
        Matrix multiplication

        result = self * other
        """

        return Matrix2D(
            self.a * other.a + self.c * other.b,
            self.b * other.a + self.d * other.b,
            self.a * other.c + self.c * other.d,
            self.b * other.c + self.d * other.d,
            self.a * other.tx + self.c * other.ty + self.tx,
            self.b * other.tx + self.d * other.ty + self.ty,
        )

    def transform_point(self, x, y):
        """
        Transform point

        return:
            (x', y')
        """

        nx = self.a * x + self.c * y + self.tx

        ny = self.b * x + self.d * y + self.ty

        return nx, ny

    # -------------------------
    # Debug
    # -------------------------

    def to_list(self):

        return [[self.a, self.c, self.tx], [self.b, self.d, self.ty], [0, 0, 1]]

    def __repr__(self):

        return (
            "Matrix2D(\n"
            f" [{self.a:.3f}, {self.c:.3f}, {self.tx:.3f}]\n"
            f" [{self.b:.3f}, {self.d:.3f}, {self.ty:.3f}]\n"
            ")"
        )
