"""
HBC Animation Clip

Version:
    HBC v0.2.8.7.2

"""


class AnimationClip:

    def __init__(self):

        self.metadata = {}

        self.tracks = []

    def add_track(self, track):

        self.tracks.append(track)

    def __repr__(self):

        return "AnimationClip(" f"tracks={len(self.tracks)}" ")"
