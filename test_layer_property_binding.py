from runtime.hierarchy import LayerTree

from runtime.binding import LayerBindingManager

from runtime.property_binding import LayerPropertyBindingManager


from animation.track import AnimationTrack

#
# Layer Tree
#

tree = LayerTree()


tree.add_layer(1, "CTRL_EYE")


tree.add_layer(2, "EYE_LID_TOP", 1)


#
# Fake track
#

track = AnimationTrack(2, "position", [])


#
# Layer Binding
#

binding_manager = LayerBindingManager(tree)


binding_manager.build([track])


#
# Property Binding
#

property_manager = LayerPropertyBindingManager(binding_manager.binding)


bindings = property_manager.build([track])


print(bindings[0])


bindings[0].apply([10, 20])


layer = tree.get(2)


print(layer.position)
