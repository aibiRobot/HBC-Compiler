from ae.keyframe import AEKeyframeConverter

position = {"a": 1, "k": [{"t": 0, "s": [100, 100]}, {"t": 30, "s": [150, 100]}]}


converter = AEKeyframeConverter()


track = converter.convert(position, "position")


print(track)


for k in track.keyframes:

    print(k.time, k.value)
