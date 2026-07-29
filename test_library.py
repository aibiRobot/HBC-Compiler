from transform.clip import AnimationClip
from transform.library import AnimationLibrary

library = AnimationLibrary()


idle = AnimationClip("idle")


blink = AnimationClip("blink")


happy = AnimationClip("happy")


library.add(idle)


library.add(blink)


library.add(happy)


print(library)


print(library.list())


print(library.get("blink"))
