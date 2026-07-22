import json

from compiler.model.project import (
    HBCProject,
    HBCLayer
)


class BodymovinParser:


    def parse(self,path):

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            data=json.load(f)



        project=HBCProject()


        project.width=data.get(
            "w",0
        )

        project.height=data.get(
            "h",0
        )


        project.fps=data.get(
            "fr",0
        )


        project.duration=(
            data.get("op",0)
            -
            data.get("ip",0)
        ) / project.fps



        for layer_data in data.get(
            "layers",
            []
        ):


            layer=HBCLayer()


            layer.name=layer_data.get(
                "nm",
                "Unknown"
            )


            layer.type=str(
                layer_data.get(
                    "ty",
                    ""
                )
            )


            layer.index=layer_data.get(
                "ind",
                0
            )


            project.layers.append(
                layer
            )


        return project