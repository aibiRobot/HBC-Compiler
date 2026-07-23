from compiler.parser.bodymovin_parser import BodymovinParser



parser=BodymovinParser()


project=parser.parse(
    "examples/eye_blink.json"
)



print("================")

print(
    "Resolution:",
    project.width,
    "x",
    project.height
)


print(
    "FPS:",
    project.fps
)


print(
    "Duration:",
    project.duration
)


print("================")


for layer in project.layers:

    print(layer)