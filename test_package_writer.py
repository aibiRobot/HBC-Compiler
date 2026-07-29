from backend.package import AnimationPackageWriter

from animation.clip import AnimationClip

from animation.track import AnimationTrack

from animation.ir import AnimationKeyframe

clip = AnimationClip()


clip.metadata = {"name": "blink", "fps": 30, "duration": 12, "target": "GC9A01", "type": "eye"}


#
# UUID Binding
#
# CTRL_EYE       = 1
# EYE_LID_TOP    = 2
#

track = AnimationTrack(
    2, "position", [AnimationKeyframe(0, [0, 0]), AnimationKeyframe(6, [0, 80]), AnimationKeyframe(12, [0, 0])]
)


clip.tracks.append(track)


writer = AnimationPackageWriter()


binary = writer.write(clip)


with open("blink.hbcanim", "wb") as f:

    f.write(binary)


print("Generated blink.hbcanim")


print("Size:", len(binary))
