"""
HBC Animation Package Inspector

Version:
    HBC v0.2.7.6.3.1


Read .hbcanim package

"""

import struct
import json
import zlib


class AnimationPackageInspector:

    MAGIC = b"HBCA"

    def inspect(self, filename):

        with open(filename, "rb") as f:

            data = f.read()

        offset = 0

        print("================================")

        print("HBC Animation Package Inspector")

        print("Version: v0.2.7.6.3.1")

        print("================================")

        #
        # Magic
        #

        magic = data[offset : offset + 4]

        offset += 4

        print("\nMagic:", magic.decode())

        if magic != self.MAGIC:

            print("ERROR: invalid package")

            return

        #
        # Version
        #

        version = struct.unpack("I", data[offset : offset + 4])[0]

        offset += 4

        print("\nVersion:", version)

        #
        # Metadata size
        #

        meta_size = struct.unpack("I", data[offset : offset + 4])[0]

        offset += 4

        #
        # Metadata
        #

        meta = data[offset : offset + meta_size]

        offset += meta_size

        metadata = json.loads(meta.decode("utf-8"))

        print("\nMetadata:")

        print(json.dumps(metadata, indent=4, ensure_ascii=False))

        #
        # Animation data
        #

        anim_data = data[offset:-4]

        print("\nAnimation Data Size:", len(anim_data))

        #
        # CRC

        stored_crc = struct.unpack("I", data[-4:])[0]

        calc_crc = zlib.crc32(data[:-4])

        print("\nCRC:")

        if stored_crc == calc_crc:

            print("PASS")

        else:

            print("FAILED")
