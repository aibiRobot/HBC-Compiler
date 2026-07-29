"""
HBC AE Bodymovin Loader

Version:
    HBC v0.2.7.1


Load Bodymovin JSON file

Convert:

JSON
 |
 v
AEDocument


"""

import json


class AEDocument:

    def __init__(self):

        self.version = None

        self.width = 0

        self.height = 0

        self.fps = 30

        self.layers = []

    def __repr__(self):

        return "AEDocument(" f"{self.width}x{self.height}, " f"fps={self.fps}, " f"layers={len(self.layers)}" ")"


class AEJsonLoader:

    def load(self, filepath):

        with open(filepath, "r", encoding="utf-8") as f:

            data = json.load(f)

        doc = AEDocument()

        doc.version = data.get("v")

        doc.width = data.get("w", 0)

        doc.height = data.get("h", 0)

        doc.fps = data.get("fr", 30)

        doc.layers = data.get("layers", [])

        return doc
