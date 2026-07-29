class RuntimeNode:

    # Semantic Name -> Runtime ID

    ID_MAP = {"EYE_WHITE": 1, "EYE_PUPIL": 2, "EYE_GLINT": 3}

    # EIR Type -> Runtime Type

    TYPE_MAP = {"ELLIPSE": 1, "RECTANGLE": 2, "PATH": 3}

    def __init__(self):

        self.id = 0

        self.type = 0

        self.render_order = 0

        self.geometry = {}

        # ==========================
        # Style System
        # ==========================

        self.style = {"fill": [255, 255, 255], "opacity": 1.0}

        self.transform = {"position": {"x": 0, "y": 0}, "scale": {"x": 1, "y": 1}, "rotation": 0}

        self.animation = {}
