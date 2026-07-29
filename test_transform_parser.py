from ae.layer import AELayer
from ae.transform import AETransformParser

layer = AELayer("PUPIL", 4)


layer.raw = {"ks": {"a": {"k": [0, 0]}, "p": {"k": [120, 100]}, "s": {"k": [150, 150]}, "r": {"k": 30}, "o": {"k": 80}}}


parser = AETransformParser()


transform = parser.parse(layer)


print(transform.position)


print(transform.scale)


print(transform.rotation)


print(transform.opacity)
