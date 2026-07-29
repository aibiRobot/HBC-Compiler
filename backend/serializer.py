"""
HBC Animation IR Serializer

Version:
    HBC v0.2.7.6.2


Convert:

AnimationClipIR

        |

        v

Binary Data


"""

import struct


from .format import HBCAnimHeader


class HBCAnimSerializer:

    def serialize(self, clip):

        data = bytearray()

        #
        # Header
        #

        data += HBCAnimHeader.MAGIC

        data += struct.pack("B", HBCAnimHeader.VERSION)

        data += struct.pack("H", clip.fps)

        data += struct.pack("I", clip.duration)

        data += struct.pack("H", len(clip.tracks))

        #
        # Tracks
        #

        for track in clip.tracks:

            data += self.write_string(track.target)

            data += self.write_string(track.property)

            data += struct.pack("H", len(track.keyframes))

            #
            # Keyframes
            #

            for key in track.keyframes:

                data += struct.pack("H", key.frame)

                value = key.value

                data += struct.pack("ff", value[0], value[1])

        return bytes(data)

    # ---------------------------------

    def write_string(self, text):

        raw = text.encode("utf-8")

        return struct.pack("B", len(raw)) + raw
