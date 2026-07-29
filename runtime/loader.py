"""
HBC Runtime Loader Prototype

Version:
    HBC v0.2.7.6.4

Load .hbcanim package

Package Structure:

HBCA Package Header

    |
    +-- Version
    |
    +-- Metadata Size
    |
    +-- Metadata

    |
    +-- Animation Binary

            |
            +-- HBCA Header
            |
            +-- FPS
            |
            +-- Duration
            |
            +-- Track Count
            |
            +-- Track Data

    |
    +-- CRC32


"""

import struct
import json


from .clip import RuntimeAnimationClip, RuntimeTrack, RuntimeKeyframe


class RuntimeLoader:

    MAGIC = b"HBCA"

    def load(self, filename):

        with open(filename, "rb") as f:

            data = f.read()

        offset = 0

        # =========================
        # Package Header
        # =========================

        magic = data[offset : offset + 4]

        offset += 4

        if magic != self.MAGIC:

            raise Exception("Invalid HBCA Package")

        #
        # Package Version
        #

        version = struct.unpack("I", data[offset : offset + 4])[0]

        offset += 4

        #
        # Metadata Size
        #

        meta_size = struct.unpack("I", data[offset : offset + 4])[0]

        offset += 4

        #
        # Metadata
        #

        meta_bytes = data[offset : offset + meta_size]

        offset += meta_size

        metadata = json.loads(meta_bytes.decode("utf-8"))

        clip = RuntimeAnimationClip()

        clip.version = version

        clip.metadata = metadata

        # =========================
        # Animation Binary Header
        # =========================

        anim_magic = data[offset : offset + 4]

        offset += 4

        if anim_magic != self.MAGIC:

            raise Exception("Invalid Animation Binary")

        #
        # Animation Version
        #

        anim_version = struct.unpack("B", data[offset : offset + 1])[0]

        offset += 1

        #
        # FPS
        #

        fps = struct.unpack("H", data[offset : offset + 2])[0]

        offset += 2

        #
        # Duration
        #

        duration = struct.unpack("I", data[offset : offset + 4])[0]

        offset += 4

        #
        # Track Count
        #

        track_count = struct.unpack("H", data[offset : offset + 2])[0]

        offset += 2

        print("Animation Header:")

        print(" Version:", anim_version)

        print(" FPS:", fps)

        print(" Duration:", duration)

        print(" Track Count:", track_count)

        # =========================
        # Track Data
        # =========================

        for _ in range(track_count):

            #
            # Target
            #

            target_len = data[offset]

            offset += 1

            target = data[offset : offset + target_len].decode("utf-8")

            offset += target_len

            #
            # Property
            #

            prop_len = data[offset]

            offset += 1

            property_name = data[offset : offset + prop_len].decode("utf-8")

            offset += prop_len

            #
            # Key Count
            #

            key_count = struct.unpack("H", data[offset : offset + 2])[0]

            offset += 2

            track = RuntimeTrack(target, property_name)

            #
            # Keyframes
            #

            for _ in range(key_count):

                frame = struct.unpack("H", data[offset : offset + 2])[0]

                offset += 2

                x, y = struct.unpack("ff", data[offset : offset + 8])

                offset += 8

                track.add_keyframe(RuntimeKeyframe(frame, [x, y]))

            clip.add_track(track)

        return clip
