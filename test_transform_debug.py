from transform.transform import HBCTransform
from transform.resolver import TransformResolver
from transform.debug import TransformDebugger


class TestNode:

    def __init__(self, name):

        self.name = name

        self.transform = HBCTransform()

        self.children = []


root = TestNode("CTRL_EYE")


pupil = TestNode("PUPIL")


root.transform.set_position(100, 100)


pupil.transform.set_position(20, 0)


root.children.append(pupil)


resolver = TransformResolver()


resolver.resolve(root)


debugger = TransformDebugger()


print(debugger.dump_tree(root, resolver))
