from transform.keyframe import KeyframeTrack

position = KeyframeTrack("position")


position.add(0, [120, 120])


position.add(30, [140, 120])


print(position)


for frame in position.keyframes:

    print(frame)
