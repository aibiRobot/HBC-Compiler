import json


from compiler.eir.runtime.runtime_converter import RuntimeConverter

with open("eye.eir.json", "r", encoding="utf-8") as f:

    eir_data = json.load(f)


converter = RuntimeConverter()


runtime_project = converter.convert(eir_data)


print("==============================")

print("Runtime Project")

print("==============================")


print("Canvas:", runtime_project.width, "x", runtime_project.height)


print("FPS:", runtime_project.fps)


print()


print("Runtime Node Count:", len(runtime_project.nodes))


print("==============================")


for node in runtime_project.nodes:

    print("------------------------------")

    print("ID:", node.id)

    print("TYPE:", node.type)

    print("Render Order:", node.render_order)

    print("Geometry:", node.geometry)

    print("Style:", node.style)

    print("Transform:", node.transform)
