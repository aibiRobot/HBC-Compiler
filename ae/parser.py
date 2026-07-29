"""
HBC AE Layer Parser

Version:
    HBC v0.2.7.2


Convert:

AEDocument.layers

        |

AELayer Tree


"""

from .layer import AELayer


class AELayerParser:

    def parse(self, document):

        layers = {}

        #
        # First pass:
        # create layer objects
        #

        for item in document.layers:

            layer = AELayer(item.get("nm", "Unnamed"), item.get("ty", 0))

            layer.raw = item

            #
            # AE layer id

            layer.id = item.get("ind")

            layer.parent = item.get("parent")

            layers[layer.id] = layer

        #
        # Second pass:
        # build hierarchy
        #

        roots = []

        for layer in layers.values():

            if layer.parent:

                parent = layers.get(layer.parent)

                if parent:

                    parent.add_child(layer)

            else:

                roots.append(layer)

        return roots
