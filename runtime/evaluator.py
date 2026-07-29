"""
HBC Runtime Keyframe Evaluator

Version:
    HBC v0.2.8.3


Evaluate runtime animation value
using Interpolation Engine


"""

from runtime.interpolation import InterpolationEngine


class KeyframeEvaluator:

    def __init__(self):

        self.interpolator = InterpolationEngine()

    def evaluate(self, track, frame, mode="linear"):

        keys = track.keyframes

        if len(keys) == 0:

            return None

        #
        # Before first keyframe
        #

        if frame <= keys[0].frame:

            return keys[0].value

        #
        # After last keyframe
        #

        if frame >= keys[-1].frame:

            return keys[-1].value

        #
        # Find keyframe interval
        #

        for i in range(len(keys) - 1):

            key_a = keys[i]

            key_b = keys[i + 1]

            if frame >= key_a.frame and frame <= key_b.frame:

                return self.interpolate(key_a, key_b, frame, mode)

        return None

    def interpolate(self, key_a, key_b, frame, mode="linear"):

        frame_range = key_b.frame - key_a.frame

        if frame_range == 0:

            return key_a.value

        #
        # normalized time
        #

        t = (frame - key_a.frame) / frame_range

        result = []

        #
        # Vector interpolation
        #

        for start, end in zip(key_a.value, key_b.value):

            value = self.interpolator.interpolate(start, end, t, mode)

            result.append(value)

        return result
