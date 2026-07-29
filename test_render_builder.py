"""
HBC v0.2.8.8.1

Render Command Builder Test

"""

from runtime.layer import LayerNode

from runtime.render_builder import RenderCommandBuilder

#
# Create Layer Tree
#

root = LayerNode(1, "CTRL_EYE")


eye = LayerNode(2, "EYE_WHITE")


pupil = LayerNode(3, "PUPIL")


#
# Hierarchy
#

root.add_child(eye)


eye.add_child(pupil)


#
# Build Render Commands
#

builder = RenderCommandBuilder()


buffer = builder.build(root)


print("Command Count:", len(buffer))


for command in buffer:

    print(command)
