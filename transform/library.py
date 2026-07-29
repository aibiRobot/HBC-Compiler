"""
HBC Animation Library

Version:
    HBC v0.2.6.4.3


Animation resource manager.


Structure:

AnimationLibrary

    |
    +-- AnimationClip

        |
        +-- Tracks

"""


class AnimationLibrary:

    def __init__(self):

        self.clips = {}

    # ---------------------------------
    # Add Animation
    # ---------------------------------

    def add(self, clip):
        """
        Register animation clip
        """

        self.clips[clip.name] = clip

    # ---------------------------------
    # Remove
    # ---------------------------------

    def remove(self, name):

        if name in self.clips:

            del self.clips[name]

    # ---------------------------------
    # Get
    # ---------------------------------

    def get(self, name):

        return self.clips.get(name)

    # ---------------------------------
    # Exists
    # ---------------------------------

    def has(self, name):

        return name in self.clips

    # ---------------------------------
    # List
    # ---------------------------------

    def list(self):

        return list(self.clips.keys())

    # ---------------------------------
    # Debug
    # ---------------------------------

    def __repr__(self):

        return "AnimationLibrary(" f"{len(self.clips)} clips" ")"
