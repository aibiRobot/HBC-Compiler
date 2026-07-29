"""
HBC Runtime Loader

Version:
    HBC v0.2.8.7.2

UUID Layer Binding Loader

"""

import struct
import zlib


from animation.track import AnimationTrack

# from animation.ir import AnimationKeyframe
from runtime.keyframe import RuntimeKeyframe

from animation.clip import AnimationClip

MAGIC = b"HBCA"

VERSION = 2


class RuntimeLoader:

    def load(self, filename):

        with open(filename, "rb") as f:

            data = f.read()

        offset = 0

        #
        # Magic
        #

        magic = data[0:4]

        offset += 4

        if magic != MAGIC:

            raise Exception("Invalid Animation Magic")

        #
        # Version
        #

        (version,) = struct.unpack_from("<I", data, offset)

        offset += 4

        if version != VERSION:

            raise Exception(f"Unsupported version {version}")

        #
        # Metadata
        #

        (name_len,) = struct.unpack_from("<H", data, offset)

        offset += 2

        name = data[offset : offset + name_len].decode("utf-8")

        offset += name_len

        fps, duration = struct.unpack_from("<II", data, offset)

        offset += 8

        (track_count,) = struct.unpack_from("<I", data, offset)

        offset += 4

        clip = AnimationClip()

        clip.metadata = {"name": name, "fps": fps, "duration": duration}

        #
        # Tracks
        #

        for i in range(track_count):

            #
            # UUID
            #

            (layer_id,) = struct.unpack_from("<I", data, offset)

            offset += 4

            #
            # Property
            #

            (prop_len,) = struct.unpack_from("<H", data, offset)

            offset += 2

            prop = data[offset : offset + prop_len].decode("utf-8")

            offset += prop_len

            #
            # Keyframes
            #

            (key_count,) = struct.unpack_from("<I", data, offset)

            offset += 4

            keys = []

            for k in range(key_count):

                (frame,) = struct.unpack_from("<I", data, offset)

                offset += 4

                x, y = struct.unpack_from("<ff", data, offset)

                offset += 8

                keys.append(RuntimeKeyframe(frame, [x, y]))

            track = AnimationTrack(layer_id, prop, keys)

            clip.tracks.append(track)

        #
        # CRC verify
        #

        (stored_crc,) = struct.unpack_from("<I", data, offset)

        calc_crc = zlib.crc32(data[:-4])

        if stored_crc != calc_crc:

            raise Exception("CRC mismatch")

        return clip
