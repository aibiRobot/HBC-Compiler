from transform.keyframe import KeyframeTrack

track = KeyframeTrack("position")


track.add(0, [120, 120])


track.add(30, [150, 120])


for frame in [0, 5, 15, 30]:

    value = track.sample(frame)

    print("Frame:", frame, "Value:", value)
