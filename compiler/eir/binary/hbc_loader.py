import struct


from compiler.eir.runtime.runtime_project import RuntimeProject

from compiler.eir.runtime.runtime_node import RuntimeNode


from compiler.eir.binary.hbc_format import MAGIC


class HBCLoader:

    def load(self, filename):

        with open(filename, "rb") as f:

            data = f.read()

        offset = 0

        # Header

        magic = data[offset : offset + 4]

        offset += 4

        if magic != MAGIC:

            raise Exception("Invalid HBC file")

        version = data[offset]

        offset += 1

        # Canvas

        width, height, fps = struct.unpack_from("<HHB", data, offset)

        offset += 5

        project = RuntimeProject()

        project.width = width

        project.height = height

        project.fps = fps

        # Node count

        count = data[offset]

        offset += 1

        for i in range(count):

            node = self.read_node(data, offset)

            offset = node[1]

            project.nodes.append(node[0])

        return project

    def read_node(self, data, offset):

        node = RuntimeNode()

        node.id = data[offset]

        offset += 1

        node.type = data[offset]

        offset += 1

        node.render_order = struct.unpack_from("<H", data, offset)[0]

        offset += 2

        if node.type == 1:

            cx, cy, radius = struct.unpack_from("<hhh", data, offset)

            offset += 6

            node.geometry = {"cx": cx, "cy": cy, "radius": radius}

        return node, offset
