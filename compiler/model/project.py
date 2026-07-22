class HBCProject:

    def __init__(self):

        self.name = ""

        self.width = 0
        self.height = 0

        self.fps = 0

        self.duration = 0

        self.layers = []


class HBCLayer:

    def __init__(self):

        self.name = ""

        self.type = ""

        self.parent = None

        self.index = 0

        self.visible = True