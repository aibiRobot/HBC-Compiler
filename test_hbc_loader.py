from compiler.eir.binary.hbc_loader import HBCLoader

loader = HBCLoader()


project = loader.load("eye.hbc")


print("===================")

print("Loaded HBC")

print("===================")


print("Canvas:", project.width, "x", project.height)


print("FPS:", project.fps)


print("Node Count:", len(project.nodes))


for node in project.nodes:

    print("----------------")

    print("ID:", node.id)

    print("TYPE:", node.type)

    print("Render:", node.render_order)

    print("Geometry:", node.geometry)

    print("Style:", node.style)
