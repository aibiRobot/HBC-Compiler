class HBCProject:

    def __init__(self):

        self.name = ""

        # composition
        self.width = 0
        self.height = 0

        self.fps = 0

        self.start_frame = 0
        self.end_frame = 0

        self.duration = 0


        # layers

        self.layers = []


    def add_layer(self, layer):

        self.layers.append(layer)



class HBCLayer:

    def __init__(self):

        self.name = ""

        # Bodymovin layer type

        self.type = 0

        self.index = 0


        self.parent = None


        self.hidden = False


    def __repr__(self):

        return (
            f"Layer("
            f"{self.name}, "
            f"type={self.type}"
            f")"
        )