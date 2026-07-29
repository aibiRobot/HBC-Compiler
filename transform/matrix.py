"""
HBC Matrix2D

Version:
    HBC v0.2.8.7


2D affine transform matrix

"""


class Matrix2D:

    def __init__(self, a=1.0, b=0.0, c=0.0, d=1.0, tx=0.0, ty=0.0):

        self.a = a

        self.b = b

        self.c = c

        self.d = d

        self.tx = tx

        self.ty = ty

    def __mul__(self, other):
        """
        Matrix multiplication


        self * other


        | a c tx |
        | b d ty |
        | 0 0  1 |


        """

        if not isinstance(other, Matrix2D):

            raise TypeError("Matrix2D can only multiply Matrix2D")

        result = Matrix2D()

        result.a = self.a * other.a + self.c * other.b

        result.b = self.b * other.a + self.d * other.b

        result.c = self.a * other.c + self.c * other.d

        result.d = self.b * other.c + self.d * other.d

        result.tx = self.a * other.tx + self.c * other.ty + self.tx

        result.ty = self.b * other.tx + self.d * other.ty + self.ty

        return result

    def copy(self):

        return Matrix2D(self.a, self.b, self.c, self.d, self.tx, self.ty)

    def __repr__(self):

        return (
            "Matrix2D(\n"
            f"  [{self.a:.3f}, {self.c:.3f}, {self.tx:.3f}]\n"
            f"  [{self.b:.3f}, {self.d:.3f}, {self.ty:.3f}]\n"
            ")"
        )
