from animation.ir import AnimationClipIR, AnimationTrack


from backend.serializer import HBCAnimSerializer

# 创建 Animation IR

clip = AnimationClipIR("blink")


track = AnimationTrack("EYE_LID_TOP", "position")


track.add_keyframe(0, [0, 0])


track.add_keyframe(6, [0, 80])


track.add_keyframe(12, [0, 0])


clip.add_track(track)


# Serializer

serializer = HBCAnimSerializer()


binary = serializer.serialize(clip)


print("Binary Size:", len(binary))


print(binary[:20])


# ==============================
# 保存 hbcanim 文件
# ==============================

with open("blink.hbcanim", "wb") as f:

    f.write(binary)


print("Generated: blink.hbcanim")
