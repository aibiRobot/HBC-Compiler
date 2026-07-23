class RenderOrderGenerator:

    def generate(self, project):

        layers = project.layers

        layers = sorted(layers, key=lambda x: x.render_order)

        return layers
