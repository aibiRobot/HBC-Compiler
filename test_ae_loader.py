from ae.loader import AEJsonLoader

loader = AEJsonLoader()


doc = loader.load("test_eye.json")


print(doc)


for layer in doc.layers:

    print(layer["nm"])
