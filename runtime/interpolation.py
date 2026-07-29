"""
HBC Runtime Interpolation Engine

Version:
    HBC v0.2.8.3


Runtime value interpolation


"""

import math


class InterpolationEngine:

    LINEAR = "linear"

    EASE_IN = "ease_in"

    EASE_OUT = "ease_out"

    EASE_IN_OUT = "ease_in_out"

    HOLD = "hold"

    def interpolate(self, start, end, t, mode=LINEAR):

        #
        # Clamp
        #

        t = max(0.0, min(1.0, t))

        if mode == self.HOLD:

            factor = 0

        elif mode == self.EASE_IN:

            factor = self.ease_in(t)

        elif mode == self.EASE_OUT:

            factor = self.ease_out(t)

        elif mode == self.EASE_IN_OUT:

            factor = self.ease_in_out(t)

        else:

            factor = t

        return start + (end - start) * factor

    def ease_in(self, t):

        return t * t

    def ease_out(self, t):

        return 1 - (1 - t) * (1 - t)

    def ease_in_out(self, t):

        if t < 0.5:

            return 2 * t * t

        else:

            return 1 - pow(-2 * t + 2, 2) / 2
