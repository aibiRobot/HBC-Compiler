from runtime.resolver import TransformResolver

resolver = TransformResolver()


matrix = resolver.resolve({"position": [120, 100], "scale": [1, 1], "rotation": 0})


print(matrix)
