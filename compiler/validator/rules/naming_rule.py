import re


class NamingRule:

    def validate(self, layer, result):

        name = layer.name

        pattern = r"^[A-Z][A-Z0-9_]*$"

        if not re.match(pattern, name):

            result.add("WARNING", f"Invalid layer name format: {name}")
