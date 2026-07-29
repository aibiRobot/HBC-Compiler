"""
HBC Animation Clip System

Version:
    HBC v0.2.6.4.1


Animation resource container.


Structure:

AnimationClip

    |
    +-- Layer Animation

            |
            +-- Property Track


Example:

Blink

    EYE_LID_TOP
        position

    EYE_LID_BOTTOM
        position

"""


class AnimationClip:

    def __init__(self, name, fps=30):

        # Clip name

        self.name = name

        # Frame rate

        self.fps = fps

        # Total frames

        self.duration = 0

        #

        # {
        #
        #   "layer":
        #
        #       {
        #           "position":
        #               KeyframeTrack
        #       }
        #
        # }
        #

        self.tracks = {}

    # ---------------------------------
    # Add Track
    # ---------------------------------

    def add_track(self, layer_name, property_name, track):

        if layer_name not in self.tracks:

            self.tracks[layer_name] = {}

        self.tracks[layer_name][property_name] = track

        self.update_duration()

    # ---------------------------------
    # Duration
    # ---------------------------------

    def update_duration(self):

        max_frame = 0

        for layer in self.tracks.values():

            for track in layer.values():

                last = track.last()

                if last:

                    max_frame = max(max_frame, last.time)

        self.duration = max_frame

    # ---------------------------------
    # Get Track
    # ---------------------------------

    def get_track(self, layer, property_name):

        if layer not in self.tracks:

            return None

        return self.tracks[layer].get(property_name)

    # ---------------------------------
    # Debug
    # ---------------------------------

    def __repr__(self):

        return (
            "AnimationClip("
            f"name={self.name}, "
            f"fps={self.fps}, "
            f"duration={self.duration}, "
            f"layers={len(self.tracks)}"
            ")"
        )
