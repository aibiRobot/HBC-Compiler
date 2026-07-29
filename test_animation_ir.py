from animation.ir import AnimationClipIR, AnimationTrack

clip = AnimationClipIR("blink")


track = AnimationTrack("EYE_LID_TOP", "position")


track.add_keyframe(0, [0, 0])


track.add_keyframe(6, [0, 80])


track.add_keyframe(12, [0, 0])


clip.add_track(track)


print(clip)


for t in clip.tracks:

    print(t)

    for k in t.keyframes:

        print(k)
