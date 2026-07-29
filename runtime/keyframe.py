"""
HBC Runtime Keyframe

Version:
    HBC v0.2.8.7.2.1


Runtime independent keyframe model


"""


class RuntimeKeyframe:

    def __init__(self, frame, value):

        #
        # Frame index
        #

        self.frame = frame

        #
        # Runtime value
        #
        # position:
        # [x,y]
        #
        # scalar:
        # [value]
        #

        self.value = value

    def __repr__(self):

        return "RuntimeKeyframe(" f"frame={self.frame}, " f"value={self.value}" ")"
