"""
HBC Animation Package Writer

Version:
    HBC v0.2.8.7.2


Layer UUID Binding format


"""

import struct
import zlib

MAGIC = b"HBCA"


VERSION = 2


class AnimationPackageWriter:

    def __init__(self):

        pass

    def write(self, clip):

        data = bytearray()

        #
        # Magic
        #

        data.extend(MAGIC)

        #
        # Version
        #

        data.extend(struct.pack("<I", VERSION))

        #
        # Metadata
        #

        metadata = clip.metadata

        name = metadata.get("name", "").encode("utf-8")

        data.extend(struct.pack("<H", len(name)))

        data.extend(name)

        fps = metadata.get("fps", 30)

        duration = metadata.get("duration", 0)

        data.extend(struct.pack("<II", fps, duration))

        #
        # Track count
        #

        data.extend(struct.pack("<I", len(clip.tracks)))

        #
        # Tracks
        #

        for track in clip.tracks:

            #
            # UUID Layer ID
            #

            data.extend(struct.pack("<I", track.layer_id))

            #
            # Property
            #

            prop = track.property.encode("utf-8")

            data.extend(struct.pack("<H", len(prop)))

            data.extend(prop)

            #
            # Keyframes
            #

            data.extend(struct.pack("<I", len(track.keyframes)))

            for key in track.keyframes:

                data.extend(struct.pack("<I", key.frame))

                #
                # value type:
                #
                # 2 floats
                #

                data.extend(struct.pack("<ff", key.value[0], key.value[1]))

        #
        # CRC
        #

        crc = zlib.crc32(data)

        data.extend(struct.pack("<I", crc))

        return bytes(data)
