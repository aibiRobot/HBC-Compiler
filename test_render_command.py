from runtime.render_command import DrawCommand, RenderCommandBuffer

buffer = RenderCommandBuffer()


cmd1 = DrawCommand(layer_id=1, resource="EYE_WHITE", opacity=1.0, z_order=0)


cmd2 = DrawCommand(layer_id=2, resource="PUPIL", opacity=0.8, z_order=1)


buffer.add(cmd2)

buffer.add(cmd1)


buffer.sort()


print("Command Count:", len(buffer))


for cmd in buffer:

    print(cmd)
