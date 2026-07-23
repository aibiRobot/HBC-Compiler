def info(self):

    return {"name": self.name, "type": self.type, "index": self.index, "parent": self.parent, "hidden": self.hidden}


class HBCLayer:

    def __init__(self):

        # 原始信息

        self.name = ""

        self.type = 0

        self.index = 0

        self.parent = None

        # HBC语义信息

        self.semantic = "UNKNOWN"

        self.category = "UNKNOWN"

        self.render_order = 0
