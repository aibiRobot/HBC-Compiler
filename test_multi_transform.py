from runtime.resolver import TransformResolver

resolver = TransformResolver()


matrix = resolver.resolve({"position": [120, 100], "scale": [2, 2], "rotation": 45, "opacity": 0.5})


print(matrix)

print(resolver.state)
