from transform.transform import HBCTransform
from transform.keyframe import KeyframeTrack
from transform.animated_resolver import AnimatedTransformResolver


class TestNode:

    def __init__(self, name):

        self.name = name

        self.transform = HBCTransform()

        self.children = []

        self.animation = {}


root = TestNode("PUPIL")


position = KeyframeTrack("position")


position.add(0, [100, 100])


position.add(30, [160, 100])


root.animation["position"] = position


resolver = AnimatedTransformResolver()


for frame in [0, 15, 30]:

    result = resolver.resolve(root, frame)

    print("Frame:", frame)

    print(result["PUPIL"])
