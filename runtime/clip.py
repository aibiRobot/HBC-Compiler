"""
HBC Runtime Animation Model

Version:
    HBC v0.2.7.6.4


Runtime data structure

"""


class RuntimeKeyframe:

    def __init__(self, frame, value):

        self.frame = frame

        self.value = value

    def __repr__(self):

        return f"Keyframe(" f"{self.frame}," f"{self.value})"


class RuntimeTrack:

    def __init__(self, target, property_name):

        self.target = target

        self.property = property_name

        self.keyframes = []

    def add_keyframe(self, key):

        self.keyframes.append(key)

    def __repr__(self):

        return f"Track(" f"{self.target}." f"{self.property}," f"{len(self.keyframes)} keys)"


class RuntimeAnimationClip:

    def __init__(self):

        self.version = 0

        self.metadata = {}

        self.tracks = []

    def add_track(self, track):

        self.tracks.append(track)

    def __repr__(self):

        return f"AnimationClip(" f"tracks={len(self.tracks)})"
