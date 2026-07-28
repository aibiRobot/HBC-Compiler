class PropertyMapper:

    def map_geometry(self, layer):

        if layer is None:
            return None

        geometry = {}

        # Shape类型

        if hasattr(layer, "shape"):

            shape = layer.shape

            if shape["type"] == "ellipse":

                geometry["cx"] = shape["cx"]

                geometry["cy"] = shape["cy"]

                # geometry["radius"] = shape["diameter"] / 2

                geometry["radius"] = int(shape["diameter"] / 2)

        return geometry
