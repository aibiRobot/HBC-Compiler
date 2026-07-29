"""
HBC Animation Intermediate Representation

Version:
    HBC v0.2.7.5


Animation IR Core Model


"""


class AnimationKeyframe:

    def __init__(self, frame, value):

        self.frame = frame

        self.value = value

        # interpolation info

        self.interpolation = "linear"

    def __repr__(self):

        return "Keyframe(" f"frame={self.frame}, " f"value={self.value}" ")"


class AnimationTrack:

    def __init__(self, target, property_name):

        self.target = target

        self.property = property_name

        self.keyframes = []

    def add_keyframe(self, frame, value):

        self.keyframes.append(AnimationKeyframe(frame, value))

    def __repr__(self):

        return "AnimationTrack(" f"{self.target}.{self.property}, " f"{len(self.keyframes)} keys" ")"


class AnimationClipIR:

    def __init__(self, name, fps=30):

        self.name = name

        self.fps = fps

        self.duration = 0

        self.tracks = []

    def add_track(self, track):

        self.tracks.append(track)

        self.update_duration()

    def update_duration(self):

        max_frame = 0

        for track in self.tracks:

            if track.keyframes:

                frame = track.keyframes[-1].frame

                max_frame = max(max_frame, frame)

        self.duration = max_frame

    def __repr__(self):

        return "AnimationClipIR(" f"name={self.name}, " f"tracks={len(self.tracks)}, " f"duration={self.duration}" ")"
