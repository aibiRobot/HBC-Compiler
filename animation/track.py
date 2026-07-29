"""
HBC Animation Track

Version:
    HBC v0.2.8.7.2


Animation track with Layer UUID binding


"""


class AnimationTrack:

    def __init__(self, layer_id, property, keyframes=None):

        #
        # Runtime stable layer id
        #

        self.layer_id = layer_id

        #
        # Animated property
        #
        # position
        # scale
        # rotation
        # opacity
        #

        self.property = property

        #
        # Keyframe list
        #

        self.keyframes = keyframes if keyframes else []

    def add_keyframe(self, keyframe):

        self.keyframes.append(keyframe)

    def __repr__(self):

        return "Track(" f"layer_id={self.layer_id}, " f"{self.property}, " f"{len(self.keyframes)} keys" ")"
