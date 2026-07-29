class RuntimeNode:

    # Node ID
    # Semantic Name -> Runtime ID

    ID_MAP = {"EYE_WHITE": 1, "EYE_PUPIL": 2, "EYE_GLINT": 3}

    # Geometry Type
    # EIR Type -> Runtime Type

    TYPE_MAP = {"ELLIPSE": 1, "RECTANGLE": 2, "PATH": 3}

    def __init__(self):

        self.id = 0

        self.type = 0

        self.render_order = 0

        self.geometry = {}

        self.style = {}

        self.transform = {}

        self.animation = {}
