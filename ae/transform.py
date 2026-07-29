"""
HBC AE Transform Parser

Version:
    HBC v0.2.7.3


Convert:

Bodymovin Transform

        |

HBCTransform


"""

from transform.transform import HBCTransform


class AETransformParser:

    def parse(self, layer):

        hbc_transform = HBCTransform()

        ks = layer.raw.get("ks", {})

        #
        # Anchor
        #

        if "a" in ks:

            hbc_transform.anchor = self.read_value(ks["a"])

        #
        # Position
        #

        if "p" in ks:

            hbc_transform.position = self.read_value(ks["p"])

        #
        # Scale
        #

        if "s" in ks:

            scale = self.read_value(ks["s"])

            hbc_transform.scale = [scale[0] / 100.0, scale[1] / 100.0]

        #
        # Rotation
        #

        if "r" in ks:

            hbc_transform.rotation = self.read_value(ks["r"])

        #
        # Opacity
        #

        if "o" in ks:

            opacity = self.read_value(ks["o"])

            hbc_transform.opacity = opacity / 100.0

        return hbc_transform

    # --------------------------------
    # Read AE property
    # --------------------------------

    def read_value(self, prop):

        value = prop.get("k")

        #
        # Static value
        #

        if not isinstance(value, list):

            return value

        #
        # Vector
        #

        return value
