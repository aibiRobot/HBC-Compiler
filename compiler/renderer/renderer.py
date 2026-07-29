from compiler.renderer.primitives import draw_ellipse


class Renderer:

    def __init__(self, framebuffer):

        self.framebuffer = framebuffer

    def render(self, project):

        self.framebuffer.clear((0, 0, 0))

        nodes = sorted(project.nodes, key=lambda x: x.render_order)

        for node in nodes:

            self.draw_node(node)

    def draw_node(self, node):

        print("DRAW NODE:", node.id, node.type)

        if node.type != 1:

            return

        geometry = node.geometry

        # ==========================
        # Style System
        # ==========================

        color = node.style.get("fill", [255, 255, 255])

        color = tuple(color)

        draw_ellipse(self.framebuffer, geometry["cx"], geometry["cy"], geometry["radius"], color)
