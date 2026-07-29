from runtime.loader import RuntimeLoader

from runtime.keyframe import RuntimeKeyframe

loader = RuntimeLoader()


clip = loader.load("blink.hbcanim")


track = clip.tracks[0]


print(track)


for key in track.keyframes:

    print(key)


print(type(track.keyframes[0]))
