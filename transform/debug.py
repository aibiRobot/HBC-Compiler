"""
HBC Transform Debug Layer

Version:
    HBC v0.2.6.2.1


Purpose:

Human readable transform inspection.

Used for:

Semantic Tree
        |
        v
Transform Resolver
        |
        v
World Matrix


"""


class TransformDebugger:

    def __init__(self):

        self.lines = []

    # ---------------------------------
    # Public API
    # ---------------------------------

    def dump_tree(self, root, resolver):
        """
        Dump complete transform tree
        """

        self.lines.clear()

        self.lines.append("HBC Transform Debug")

        self.lines.append("=" * 40)

        self._dump_node(root, resolver, depth=0)

        return "\n".join(self.lines)

    # ---------------------------------
    # Recursive dump
    # ---------------------------------

    def _dump_node(self, node, resolver, depth):

        indent = "    " * depth

        self.lines.append("")

        self.lines.append(f"{indent}Node: {node.name}")

        self.lines.append(f"{indent}{'-'*30}")

        self.dump_transform(node, indent)

        world = resolver.get_world_matrix(node.name)

        if world:

            self.lines.append(f"{indent}World Matrix:")

            self.lines.append(self.format_matrix(world, indent))

        for child in node.children:

            self._dump_node(child, resolver, depth + 1)

    # ---------------------------------
    # Transform info
    # ---------------------------------

    def dump_transform(self, node, indent=""):

        t = node.transform

        self.lines.append(f"{indent}Position : {t.position}")

        self.lines.append(f"{indent}Scale    : {t.scale}")

        self.lines.append(f"{indent}Rotation : {t.rotation}")

        self.lines.append(f"{indent}Anchor   : {t.anchor}")

        self.lines.append(f"{indent}Opacity  : {t.opacity}")

        self.lines.append(f"{indent}Local Matrix:")

        self.lines.append(self.format_matrix(t.local_matrix(), indent))

    # ---------------------------------
    # Matrix formatter
    # ---------------------------------

    def format_matrix(self, matrix, indent=""):

        rows = matrix.to_list()

        result = ""

        for row in rows[:2]:

            result += f"{indent}" f"[ " f"{row[0]:.3f} " f"{row[1]:.3f} " f"{row[2]:.3f}" f" ]\n"

        return result.rstrip()
