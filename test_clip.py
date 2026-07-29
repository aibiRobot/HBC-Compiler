from transform.clip import AnimationClip
from transform.keyframe import KeyframeTrack

clip = AnimationClip("Blink", fps=30)


lid = KeyframeTrack("position")


lid.add(0, [0, 0])


lid.add(10, [0, 50])


clip.add_track("EYE_LID_TOP", "position", lid)


print(clip)


print(clip.tracks)
