from animation.ir import AnimationClipIR, AnimationTrack


from backend.package import AnimationPackageWriter

clip = AnimationClipIR("blink")


track = AnimationTrack("EYE_LID_TOP", "position")


track.add_keyframe(0, [0, 0])


track.add_keyframe(6, [0, 80])


track.add_keyframe(12, [0, 0])


clip.add_track(track)


writer = AnimationPackageWriter()


binary = writer.build(clip, {"name": "blink", "target": "GC9A01", "fps": 30, "type": "eye"})


with open("blink.hbcanim", "wb") as f:

    f.write(binary)


print("Generated blink.hbcanim")


print("Size:", len(binary))
