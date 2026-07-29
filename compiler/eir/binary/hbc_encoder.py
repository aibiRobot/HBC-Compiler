import struct


from compiler.eir.binary.hbc_format import MAGIC, VERSION, ELLIPSE


class HBCEncoder:

    def encode(self, runtime_project, filename):

        data = bytearray()

        # =================
        # Header
        # =================

        data.extend(MAGIC)

        data.append(VERSION)

        # =================
        # Canvas
        # =================

        data.extend(struct.pack("<HHB", runtime_project.width, runtime_project.height, runtime_project.fps))

        # =================
        # Node Count
        # =================

        data.append(len(runtime_project.nodes))

        # =================
        # Nodes
        # =================

        for node in runtime_project.nodes:

            data.extend(self.encode_node(node))

        with open(filename, "wb") as f:

            f.write(data)

    def encode_node(self, node):

        buffer = bytearray()

        # ID

        buffer.append(node.id)

        # TYPE

        buffer.append(node.type)

        # Render Order

        buffer.extend(struct.pack("<H", node.render_order))

        # =================
        # Geometry
        # =================

        if node.type == ELLIPSE:

            geometry = node.geometry

            buffer.extend(struct.pack("<hhh", geometry["cx"], geometry["cy"], geometry["radius"]))

        # =================
        # Style
        # =================

        style = node.style

        color = style.get("fill", [255, 255, 255])

        buffer.append(color[0])

        buffer.append(color[1])

        buffer.append(color[2])

        opacity = style.get("opacity", 1.0)

        alpha = int(opacity * 255)

        buffer.append(alpha)

        return buffer
