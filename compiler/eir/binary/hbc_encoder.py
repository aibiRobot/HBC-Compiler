import struct


from compiler.eir.binary.hbc_format import MAGIC, VERSION, ELLIPSE


class HBCEncoder:

    def encode(self, runtime_project, filename):

        data = bytearray()

        # Header

        data.extend(MAGIC)

        data.append(VERSION)

        # Canvas

        data.extend(struct.pack("<HHB", runtime_project.width, runtime_project.height, runtime_project.fps))

        # Node count

        data.append(len(runtime_project.nodes))

        # Nodes

        for node in runtime_project.nodes:

            data.extend(self.encode_node(node))

        with open(filename, "wb") as f:

            f.write(data)

    def encode_node(self, node):

        buffer = bytearray()

        # buffer.append(node.type)

        buffer.append(node.id)

        buffer.append(node.type)

        buffer.extend(struct.pack("<H", node.render_order))

        if node.type == ELLIPSE:

            geometry = node.geometry

            buffer.extend(struct.pack("<hhh", geometry["cx"], geometry["cy"], geometry["radius"]))

        return buffer
