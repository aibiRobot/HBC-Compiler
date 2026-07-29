from compiler.eir.runtime.runtime_node import RuntimeNode

from compiler.eir.runtime.runtime_project import RuntimeProject


class RuntimeConverter:

    def convert(self, eir):

        project = RuntimeProject()

        project.width = eir["canvas"]["width"]

        project.height = eir["canvas"]["height"]

        project.fps = eir["canvas"]["fps"]

        for node in eir["nodes"]:

            runtime_node = RuntimeNode()

            # ==========================
            # Basic Info
            # ==========================

            runtime_node.id = RuntimeNode.ID_MAP[node["id"]]

            runtime_node.type = RuntimeNode.TYPE_MAP[node["type"]]

            runtime_node.render_order = node["render_order"]

            # ==========================
            # Geometry
            # ==========================

            runtime_node.geometry = node["geometry"]

            # ==========================
            # Style System
            # ==========================

            if "style" in node:

                runtime_node.style = node["style"]

            # ==========================
            # Transform
            # ==========================

            if "transform" in node:

                runtime_node.transform = node["transform"]

            # ==========================
            # Animation
            # ==========================

            if "animation" in node:

                runtime_node.animation = node["animation"]

            project.nodes.append(runtime_node)

        return project
