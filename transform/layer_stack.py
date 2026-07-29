"""
HBC Animation Layer Stack

Manage multiple animation layers.

"""


class AnimationLayerStack:

    def __init__(self):

        self.layers = []

    def add(self, layer):

        self.layers.append(layer)

        self.sort()

    def sort(self):

        self.layers.sort(key=lambda x: x.priority)

    def remove(self, name):

        self.layers = [l for l in self.layers if l.name != name]

    def get(self, name):

        for layer in self.layers:

            if layer.name == name:

                return layer

        return None

    def __repr__(self):

        return f"AnimationLayerStack(" f"{len(self.layers)} layers)"
