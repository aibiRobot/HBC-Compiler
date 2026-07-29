"""
HBC Animation Package Writer

Version:
    HBC v0.2.7.6.3


Build final .hbcanim package


"""

import json
import struct
import zlib


from .serializer import HBCAnimSerializer


class AnimationPackageWriter:

    MAGIC = b"HBCA"

    VERSION = 1

    def __init__(self):

        self.serializer = HBCAnimSerializer()

    def build(self, clip, metadata=None):

        if metadata is None:

            metadata = {}

        #
        # Animation Binary
        #

        anim_data = self.serializer.serialize(clip)

        #
        # Metadata JSON
        #

        meta_data = json.dumps(metadata, ensure_ascii=False).encode("utf-8")

        package = bytearray()

        #
        # Header
        #

        package += self.MAGIC

        package += struct.pack("I", self.VERSION)

        package += struct.pack("I", len(meta_data))

        #
        # Metadata
        #

        package += meta_data

        #
        # Animation Data
        #

        package += anim_data

        #
        # CRC32
        #

        crc = zlib.crc32(package)

        package += struct.pack("I", crc)

        return bytes(package)
