class SemanticAnalyzer:

    def analyze(self, project):

        for layer in project.layers:

            self.analyze_layer(layer)

        return project

    def analyze_layer(self, layer):

        name = layer.name.upper()

        if name == "EYE_WHITE":

            layer.semantic = "EYE_WHITE"

            layer.category = "EYE_COMPONENT"

            layer.render_order = 10

        elif name == "EYE_PUPIL":

            layer.semantic = "PUPIL"

            layer.category = "EYE_COMPONENT"

            layer.render_order = 20

        elif name == "EYE_GLINT":

            layer.semantic = "GLINT"

            layer.category = "EYE_COMPONENT"

            layer.render_order = 30

        elif name == "EYE_LID_TOP":

            layer.semantic = "LID_TOP"

            layer.category = "EYE_COMPONENT"

            layer.render_order = 40

        elif name == "EYE_LID_BOTTOM":

            layer.semantic = "LID_BOTTOM"

            layer.category = "EYE_COMPONENT"

            layer.render_order = 40

        elif name == "CTRL_EYE":

            layer.semantic = "EYE_CONTROLLER"

            layer.category = "CONTROLLER"

            layer.render_order = 0

        else:

            layer.semantic = "UNKNOWN"
