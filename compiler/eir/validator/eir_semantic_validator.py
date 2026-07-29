class EIRSemanticValidator:

    def validate(self, project):

        result = {"success": True, "errors": [], "warnings": []}

        self.check_duplicate_id(project, result)

        self.check_render_order(project, result)

        self.check_geometry(project, result)

        if result["errors"]:

            result["success"] = False

        return result

    def check_duplicate_id(self, project, result):

        ids = set()

        for node in project["nodes"]:

            if node["id"] in ids:

                result["errors"].append(f"Duplicate node id: {node['id']}")

            else:

                ids.add(node["id"])

    def check_render_order(self, project, result):

        orders = {}

        for node in project["nodes"]:

            order = node["render_order"]

            if order in orders:

                result["warnings"].append(
                    f"Render order conflict: " f"{order} between " f"{orders[order]} and {node['id']}"
                )

            else:

                orders[order] = node["id"]

    def check_geometry(self, project, result):

        for node in project["nodes"]:

            node_type = node["type"]

            geometry = node["geometry"]

            if node_type == "ELLIPSE":

                required = ["cx", "cy", "radius"]

                for key in required:

                    if key not in geometry:

                        result["errors"].append(f"{node['id']} missing geometry {key}")
