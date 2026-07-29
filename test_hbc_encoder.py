import json


from compiler.eir.runtime.runtime_converter import RuntimeConverter

from compiler.eir.binary.hbc_encoder import HBCEncoder

# Load EIR

with open("eye.eir.json", "r", encoding="utf-8") as f:

    eir = json.load(f)


# EIR -> Runtime

converter = RuntimeConverter()


runtime = converter.convert(eir)


# Runtime -> Binary


encoder = HBCEncoder()


encoder.encode(runtime, "eye.hbc")


print("====================")

print("HBC Binary Generated")

print("====================")
