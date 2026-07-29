import json


class EIRExporter:

    def export(self, project, filename):

        data = self.project_to_dict(project)

        with open(filename, "w", encoding="utf-8") as f:

            json.dump(data, f, indent=4, ensure_ascii=False)

    def project_to_dict(self, project):

        data = {
            "version": project.version,
            "canvas": {"width": project.width, "height": project.height, "fps": project.fps},
            "nodes": [],
        }

        for node in project.nodes:

            data["nodes"].append(self.node_to_dict(node))

        return data

    def node_to_dict(self, node):

        return {
            "id": node.id,
            "type": node.type,
            "render_order": node.render_order,
            "geometry": node.geometry,
            "style": node.style,
            "transform": {"position": {"x": 0, "y": 0}, "scale": {"x": 1, "y": 1}, "rotation": 0},
            "animation": node.animation,
        }
