from compiler.eir.eir_node import EIRNode
from compiler.eir.eir_project import EIRProject

eir = EIRProject()


eye = EIRNode()


eye.id = "EYE_WHITE"

eye.type = "ELLIPSE"


eye.geometry = {"cx": 180, "cy": 180, "radius": 150}


eir.nodes.append(eye)


print(eir.nodes[0].id)


print(eir.nodes[0].type)


print(eir.nodes[0].geometry)
