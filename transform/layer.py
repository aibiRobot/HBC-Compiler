"""
HBC Animation Layer

Version:
    HBC v0.2.6.4.4


Animation Layer Container.


Example:


Layer:

    Idle

        priority=0

        weight=1.0


    Blink

        priority=100

        weight=1.0


"""


class AnimationLayer:

    def __init__(self, name, priority=0):

        self.name = name

        # Higher priority overrides lower

        self.priority = priority

        # Blend influence

        self.weight = 1.0

        # AnimationClip

        self.clip = None

        # Enable state

        self.enabled = True

    def set_clip(self, clip):

        self.clip = clip

    def set_weight(self, weight):

        self.weight = max(0.0, min(1.0, weight))

    def __repr__(self):

        return "AnimationLayer(" f"name={self.name}, " f"priority={self.priority}, " f"weight={self.weight}" ")"
