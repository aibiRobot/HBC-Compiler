"""
HBC AE Keyframe Converter

Version:
    HBC v0.2.7.4


Convert:

Bodymovin Keyframe

        |

HBC KeyframeTrack


"""

from transform.keyframe import KeyframeTrack, Keyframe


class AEKeyframeConverter:

    def convert(self, property_data, property_name):

        #
        # Static property
        #

        if property_data.get("a", 0) == 0:

            return self.static_track(property_data, property_name)

        #
        # Animated property
        #

        return self.animated_track(property_data, property_name)

    # --------------------------------
    # Static
    # --------------------------------

    def static_track(self, data, name):

        track = KeyframeTrack(name)

        value = data.get("k")

        track.add(0, value)

        return track

    # --------------------------------
    # Animated
    # --------------------------------

    def animated_track(self, data, name):

        track = KeyframeTrack(name)

        keyframes = data.get("k", [])

        for item in keyframes:

            frame = item.get("t", 0)

            value = item.get("s")

            if value is not None:

                track.add(frame, value)

        return track
