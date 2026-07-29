import json


from compiler.eir.runtime.runtime_converter import RuntimeConverter

# =====================================
# 读取 EIR JSON
# =====================================

with open("eye.eir.json", "r", encoding="utf-8") as f:

    eir_data = json.load(f)


# =====================================
# Runtime Converter
# =====================================

converter = RuntimeConverter()


runtime_project = converter.convert(eir_data)


# =====================================
# 输出 Runtime 信息
# =====================================

print("==============================")

print("Runtime Project")

print("==============================")


print("Canvas:")

print(runtime_project.width, "x", runtime_project.height)


print("FPS:", runtime_project.fps)


print()


print("Runtime Node Count:", len(runtime_project.nodes))


print("==============================")


for node in runtime_project.nodes:

    print("ID:", node.id)

    print("TYPE:", node.type)

    print("Render Order:", node.render_order)

    print("Geometry:")

    print(node.geometry)

    print("Transform:")

    print(node.transform)

    print("------------------------------")
