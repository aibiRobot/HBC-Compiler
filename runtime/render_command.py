"""
HBC Runtime Render Command

Version:
    HBC v0.2.8.8


Runtime render abstraction layer

"""


class DrawCommand:

    def __init__(self, layer_id, resource=None, matrix=None, opacity=1.0, z_order=0):

        self.layer_id = layer_id

        #
        # Render resource
        #
        # image / vector / shape id
        #

        self.resource = resource

        #
        # World transform matrix
        #

        self.matrix = matrix

        #
        # Alpha
        #

        self.opacity = opacity

        #
        # Render order
        #

        self.z_order = z_order

        #
        # Visibility
        #

        self.visible = True

    def __repr__(self):

        return (
            "DrawCommand("
            f"layer={self.layer_id}, "
            f"resource={self.resource}, "
            f"opacity={self.opacity}, "
            f"z={self.z_order}"
            ")"
        )


class RenderCommandBuffer:

    def __init__(self):

        self.commands = []

    def clear(self):

        self.commands.clear()

    def add(self, command):

        self.commands.append(command)

    def sort(self):

        self.commands.sort(key=lambda x: x.z_order)

    def __iter__(self):

        return iter(self.commands)

    def __len__(self):

        return len(self.commands)
