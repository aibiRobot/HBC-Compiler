"""
HBC Runtime Layer Node

Version:
    HBC v0.2.8.8.1

Runtime Layer Scene Graph Node

Responsibilities:

- Layer hierarchy
- UUID binding
- Transform state
- Render state
- World transform cache

"""

from transform.matrix import Matrix2D


class LayerNode:

    def __init__(self, uuid, name, parent_id=None):

        #
        # Layer UUID
        #
        # AnimationTrack.layer_id
        # uses this id
        #

        self.uuid = uuid

        #
        # Debug / resource name
        #

        self.name = name

        #
        # Parent UUID
        #

        self.parent_id = parent_id

        #
        # Children
        #

        self.children = []

        #
        # Hierarchy state
        #

        self.parent = None

        #
        # ==========================
        # Transform Runtime State
        # ==========================
        #

        self.position = [0.0, 0.0]

        self.scale = [1.0, 1.0]

        self.rotation = 0.0

        #
        # Local matrix
        #

        self.local_matrix = Matrix2D()

        #
        # World matrix
        #

        self.world_matrix = Matrix2D()

        #
        # ==========================
        # Render State
        # ==========================
        #

        #
        # Resource identifier
        #
        # Later:
        #
        # texture id
        # vector id
        # flash offset
        #

        self.resource = name

        #
        # Alpha
        #

        self.opacity = 1.0

        #
        # Visibility
        #

        self.visible = True

        #
        # Render order
        #

        self.z_order = 0

    def add_child(self, child):
        """
        Add child layer


        """

        child.parent = self

        child.parent_id = self.uuid

        self.children.append(child)

    def remove_child(self, child):

        if child in self.children:

            self.children.remove(child)

            child.parent = None

            child.parent_id = None

    def set_position(self, x, y):

        self.position = [float(x), float(y)]

    def set_scale(self, sx, sy):

        self.scale = [float(sx), float(sy)]

    def set_rotation(self, angle):

        self.rotation = float(angle)

    def set_opacity(self, opacity):

        self.opacity = float(opacity)

    def set_visible(self, visible):

        self.visible = bool(visible)

    def update_local_matrix(self):
        """
        Update local transform matrix

        Actual matrix generation is handled
        by Transform Resolver.

        """

        return self.local_matrix

    def __repr__(self):

        return (
            "LayerNode("
            f"id={self.uuid}, "
            f"name={self.name}, "
            f"parent={self.parent_id}, "
            f"children={len(self.children)}"
            ")"
        )
