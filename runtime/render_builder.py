"""
HBC Runtime Render Command Builder

Version:
    HBC v0.2.8.8.1


Layer Tree -> Render Command Buffer

"""

from runtime.render_command import DrawCommand, RenderCommandBuffer


class RenderCommandBuilder:

    def __init__(self):

        self.buffer = RenderCommandBuffer()

    def build(self, root):

        self.buffer.clear()

        self._build_layer(root)

        self.buffer.sort()

        return self.buffer

    def _build_layer(self, layer):

        #
        # Skip invisible layer
        #

        if not layer.visible:

            return

        #
        # Create draw command
        #

        command = DrawCommand(
            layer_id=layer.uuid,
            resource=getattr(layer, "resource", layer.name),
            matrix=layer.world_matrix,
            opacity=layer.opacity,
            z_order=getattr(layer, "z_order", 0),
        )

        self.buffer.add(command)

        #
        # Children
        #

        for child in layer.children:

            self._build_layer(child)
