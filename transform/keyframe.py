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
