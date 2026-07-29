"""
HBC Interpolation Engine

Version:
    HBC v0.2.6.3.2


Support:

- Linear interpolation
- Step interpolation
- Scalar values
- Vector values


"""


class Interpolator:

    # --------------------------------
    # Linear interpolation
    # --------------------------------

    @staticmethod
    def linear(start, end, t):
        """
        Linear interpolation


        t:
            0.0 ~ 1.0

        """

        return start + (end - start) * t

    # --------------------------------
    # Vector interpolation
    # --------------------------------

    @staticmethod
    def linear_vector(start, end, t):
        """
        Vector2 interpolation

        Example:

        [120,120]

        to

        [150,120]

        """

        return [start[0] + (end[0] - start[0]) * t, start[1] + (end[1] - start[1]) * t]

    # --------------------------------
    # Step
    # --------------------------------

    @staticmethod
    def step(start, end, t):
        """
        Hold interpolation

        """

        return start


"""
HBC Interpolation Engine

Version:
    HBC v0.2.6.3.2


Support:

- Linear interpolation
- Step interpolation
- Scalar values
- Vector values


"""


class Interpolator:

    # --------------------------------
    # Linear interpolation
    # --------------------------------

    @staticmethod
    def linear(start, end, t):
        """
        Linear interpolation


        t:
            0.0 ~ 1.0

        """

        return start + (end - start) * t

    # --------------------------------
    # Vector interpolation
    # --------------------------------

    @staticmethod
    def linear_vector(start, end, t):
        """
        Vector2 interpolation

        Example:

        [120,120]

        to

        [150,120]

        """

        return [start[0] + (end[0] - start[0]) * t, start[1] + (end[1] - start[1]) * t]

    # --------------------------------
    # Step
    # --------------------------------

    @staticmethod
    def step(start, end, t):
        """
        Hold interpolation

        """

        return start
