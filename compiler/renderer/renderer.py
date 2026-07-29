from compiler.renderer.primitives import draw_ellipse


class Renderer:

    def __init__(self, framebuffer):

        self.framebuffer = framebuffer

    def render(self, project):

        # 清屏

        self.framebuffer.clear((0, 0, 0))

        # Render Order排序

        nodes = sorted(project.nodes, key=lambda x: x.render_order)

        for node in nodes:

            self.draw_node(node)

    def draw_node(self, node):

        print("DRAW NODE:", node.id, node.type, node.geometry)

        if node.type != 1:

            return

        geometry = node.geometry

        if node.id == 1:

            color = (255, 255, 255)

        elif node.id == 2:

            color = (20, 20, 20)

        elif node.id == 3:

            color = (255, 255, 255)

        else:

            color = (255, 0, 0)

        draw_ellipse(self.framebuffer, geometry["cx"], geometry["cy"], geometry["radius"], color)
