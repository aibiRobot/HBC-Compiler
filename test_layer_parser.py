from ae.loader import AEJsonLoader
from ae.parser import AELayerParser

doc = AEJsonLoader().load("test_eye.json")


roots = AELayerParser().parse(doc)


for root in roots:

    print(root)

    for child in root.children:

        print("  ", child)
