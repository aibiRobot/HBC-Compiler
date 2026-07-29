"""
HBC Runtime Validator

Version:
    HBC v0.2.7.6.4.1


Validate .hbcanim package before loading


"""

import struct
import json
import zlib


class RuntimeValidator:

    PACKAGE_MAGIC = b"HBCA"

    SUPPORTED_VERSION = 1

    def validate(self, filename):

        print("================================")

        print("HBC Runtime Validation")

        print("================================")

        try:

            with open(filename, "rb") as f:

                data = f.read()

        except Exception as e:

            print("FILE: FAILED", e)

            return False

        result = True

        # =========================
        # Minimum Size
        # =========================

        if len(data) < 20:

            print("SIZE: FAILED")

            return False

        print("SIZE: PASS")

        offset = 0

        # =========================
        # Magic
        # =========================

        magic = data[offset : offset + 4]

        offset += 4

        if magic == self.PACKAGE_MAGIC:

            print("Magic: PASS")

        else:

            print("Magic: FAILED")

            result = False

        # =========================
        # Package Version
        # =========================

        version = struct.unpack("I", data[offset : offset + 4])[0]

        offset += 4

        if version == self.SUPPORTED_VERSION:

            print("Version: PASS")

        else:

            print("Version: FAILED", version)

            result = False

        # =========================
        # Metadata
        # =========================

        meta_size = struct.unpack("I", data[offset : offset + 4])[0]

        offset += 4

        if meta_size <= 0:

            print("Metadata: FAILED")

            result = False

        else:

            try:

                meta_bytes = data[offset : offset + meta_size]

                metadata = json.loads(meta_bytes.decode("utf-8"))

                print("Metadata: PASS")

                print(metadata)

            except Exception:

                print("Metadata: FAILED")

                result = False

        offset += meta_size

        # =========================
        # Animation Header
        # =========================

        try:

            anim_magic = data[offset : offset + 4]

            offset += 4

            if anim_magic != self.PACKAGE_MAGIC:

                print("Animation Magic: FAILED")

                result = False

            else:

                print("Animation Magic: PASS")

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

            if fps > 0 and track_count > 0:

                print("Animation Header: PASS")

            else:

                print("Animation Header: FAILED")

                result = False

        except Exception:

            print("Animation Header: FAILED")

            result = False

        # =========================
        # CRC Check
        # =========================

        try:

            stored_crc = struct.unpack("I", data[-4:])[0]

            calculated_crc = zlib.crc32(data[:-4])

            if stored_crc == calculated_crc:

                print("CRC: PASS")

            else:

                print("CRC: FAILED")

                result = False

        except Exception:

            print("CRC: FAILED")

            result = False

        print()

        if result:

            print("Result: VALID")

        else:

            print("Result: INVALID")

        return result
