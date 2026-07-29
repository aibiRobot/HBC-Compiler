from runtime.hierarchy import LayerTree


from runtime.binding import LayerBindingManager


from runtime.loader import RuntimeLoader

loader = RuntimeLoader()


clip = loader.load("blink.hbcanim")


tree = LayerTree()


tree.add_layer("CTRL_EYE")


tree.add_layer("EYE_LID_TOP", "CTRL_EYE")


manager = LayerBindingManager(tree)


binding = manager.build(clip.tracks)


print(binding)


layer = manager.resolve("EYE_LID_TOP")


print(layer)
