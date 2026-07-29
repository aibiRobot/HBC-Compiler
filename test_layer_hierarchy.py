from runtime.hierarchy import LayerTree


from runtime.world_transform import WorldTransformResolver


from transform.matrix import Matrix2D

tree = LayerTree()


root = tree.add_layer("CTRL_EYE")


pupil = tree.add_layer("EYE_PUPIL", "CTRL_EYE")


glint = tree.add_layer("GLINT", "EYE_PUPIL")


#
# Root transform
#

root.local_matrix.tx = 100

root.local_matrix.ty = 100


#
# Child transform
#

pupil.local_matrix.tx = 20


#
# Grand child
#

glint.local_matrix.tx = 5


resolver = WorldTransformResolver()


resolver.resolve(root)


print(root)

print(root.world_matrix)


print(pupil)

print(pupil.world_matrix)


print(glint)

print(glint.world_matrix)
