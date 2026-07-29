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

        # 当前只支持Ellipse

        if node.type != 1:

            return

        geometry = node.geometry

        # =========================
        # Style驱动颜色
        # =========================

        fill = node.style.get("fill", [255, 255, 255])

        color = tuple(fill)

        print("DRAW ELLIPSE:", geometry["cx"], geometry["cy"], geometry["radius"], color)

        draw_ellipse(self.framebuffer, geometry["cx"], geometry["cy"], geometry["radius"], color)
