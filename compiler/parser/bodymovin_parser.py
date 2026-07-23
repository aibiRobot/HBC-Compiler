import json

from compiler.model.project import (
    HBCProject,
    HBCLayer
)



class BodymovinParser:


    def parse(self, filename):


        with open(
            filename,
            "r",
            encoding="utf-8"
        ) as f:

            data=json.load(f)



        project=HBCProject()



        # composition

        project.width=data.get(
            "w",
            0
        )


        project.height=data.get(
            "h",
            0
        )


        project.fps=data.get(
            "fr",
            30
        )


        project.start_frame=data.get(
            "ip",
            0
        )


        project.end_frame=data.get(
            "op",
            0
        )


        if project.fps:

            project.duration=(
                project.end_frame
                -
                project.start_frame
            ) / project.fps



        # layers


        for item in data.get(
            "layers",
            []
        ):


            layer=HBCLayer()


            layer.name=item.get(
                "nm",
                "Unnamed"
            )


            layer.type=item.get(
                "ty",
                -1
            )


            layer.index=item.get(
                "ind",
                0
            )


            layer.parent=item.get(
                "parent",
                None
            )


            layer.hidden=item.get(
                "hd",
                False
            )


            project.add_layer(
                layer
            )


        return project