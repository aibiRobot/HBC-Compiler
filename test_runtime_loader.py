from runtime.loader import RuntimeLoader

loader = RuntimeLoader()


clip = loader.load("blink.hbcanim")


print(clip)


print(clip.metadata)


for track in clip.tracks:

    print(track)

    for key in track.keyframes:

        print(key)
