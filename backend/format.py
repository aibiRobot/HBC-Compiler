"""
HBC Animation Binary Format

Version:
    HBC v0.2.7.6.1


Define binary structure

"""


class HBCAnimHeader:

    MAGIC = b"HBCA"

    VERSION = 1

    def __init__(self):

        self.fps = 30

        self.duration = 0

        self.track_count = 0

    def __repr__(self):

        return "HBCAnimHeader(" f"fps={self.fps}, " f"duration={self.duration}, " f"tracks={self.track_count}" ")"


class HBCAnimTrack:

    def __init__(self):

        self.target = ""

        self.property = ""

        self.key_count = 0

    def __repr__(self):

        return "HBCAnimTrack(" f"{self.target}." f"{self.property}, " f"keys={self.key_count}" ")"
