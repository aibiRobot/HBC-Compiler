from compiler.model.validation_result import ValidationResult

from compiler.validator.rules.naming_rule import NamingRule


class HBCValidator:

    def __init__(self):

        self.naming_rule = NamingRule()

    def validate(self, project):

        result = ValidationResult()

        self.check_required_components(project, result)

        self.check_render_order(project, result)
        self.check_naming(project, result)

        return result

    def check_naming(self, project, result):

        for layer in project.layers:

            self.naming_rule.validate(layer, result)

    def check_required_components(self, project, result):

        required = [
            "EYE_WHITE",
            "PUPIL",
        ]

        semantic_list = []

        for layer in project.layers:

            semantic_list.append(layer.semantic)

        for item in required:

            if item not in semantic_list:

                result.add("ERROR", f"Missing component: {item}")

    def check_render_order(self, project, result):

        order_map = {}

        for layer in project.layers:

            order = layer.render_order

            if order not in order_map:

                order_map[order] = []

            order_map[order].append(layer)

        for order, layers in order_map.items():

            if len(layers) <= 1:

                continue

            semantics = set([layer.semantic for layer in layers])

            # 合法组合
            allowed_groups = [{"LID_TOP", "LID_BOTTOM"}]

            if semantics in allowed_groups:

                continue

            names = [layer.name for layer in layers]

            result.add("WARNING", f"Render order conflict: {order} " f"between {names}")
