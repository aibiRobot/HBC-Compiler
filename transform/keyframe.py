"""
HBC Keyframe System

Version:
    HBC v0.2.6.3.1


Purpose:

Store animation keyframes.

Support:

Position
Scale
Rotation
Opacity


"""

from .interpolation import Interpolator


class Keyframe:

    def __init__(self, time, value):
        """
        time:
            frame number


        value:
            property value

        """

        self.time = time

        self.value = value

    def __repr__(self):

        return f"Keyframe(" f"time={self.time}, " f"value={self.value}" ")"


class KeyframeTrack:

    def __init__(self, property_name):

        self.property_name = property_name

        self.keyframes = []

    # -------------------------
    # Add Keyframe
    # -------------------------

    def add(self, time, value):

        frame = Keyframe(time, value)

        self.keyframes.append(frame)

        self.sort()

    # -------------------------
    # Sort
    # -------------------------

    def sort(self):

        self.keyframes.sort(key=lambda k: k.time)

    # -------------------------
    # Info
    # -------------------------

    def first(self):

        if len(self.keyframes) == 0:

            return None

        return self.keyframes[0]

    def last(self):

        if len(self.keyframes) == 0:

            return None

        return self.keyframes[-1]

    def __repr__(self):

        return f"KeyframeTrack(" f"{self.property_name}, " f"{len(self.keyframes)} frames)"

    def sample(self, frame):
        """
        Get value at specific frame
        """

        if len(self.keyframes) == 0:
            return None

        if frame <= self.keyframes[0].time:

            return self.keyframes[0].value

        if frame >= self.keyframes[-1].time:

            return self.keyframes[-1].value

        for i in range(len(self.keyframes) - 1):

            k0 = self.keyframes[i]

            k1 = self.keyframes[i + 1]

            if k0.time <= frame and frame <= k1.time:

                t = (frame - k0.time) / (k1.time - k0.time)

                if isinstance(k0.value, list):

                    return Interpolator.linear_vector(k0.value, k1.value, t)

                else:

                    return Interpolator.linear(k0.value, k1.value, t)

        return None
