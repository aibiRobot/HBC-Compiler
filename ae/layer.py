"""
HBC AE Layer Model

Version:
    HBC v0.2.7.2


Represent Bodymovin Layer

"""


class AELayer:

    def __init__(self, name, layer_type=0):

        self.name = name

        self.type = layer_type

        # original AE data

        self.raw = None

        # parent id

        self.parent = None

        # children

        self.children = []

    def add_child(self, child):

        self.children.append(child)

    def __repr__(self):

        return "AELayer(" f"name={self.name}, " f"type={self.type}, " f"children={len(self.children)}" ")"
