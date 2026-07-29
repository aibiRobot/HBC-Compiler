from transform.clip import AnimationClip
from transform.keyframe import KeyframeTrack
from transform.player import AnimationPlayer
from transform.transform import HBCTransform


class Node:

    def __init__(self, name):

        self.name = name

        self.transform = HBCTransform()

        self.children = []

        self.animation = {}


root = Node("PUPIL")


track = KeyframeTrack("position")


track.add(0, [100, 100])


track.add(30, [160, 100])


root.animation["position"] = track


clip = AnimationClip("PupilMove", fps=30)


clip.add_track("PUPIL", "position", track)


player = AnimationPlayer()


player.load(clip, root)


player.play()


for i in range(5):

    result = player.update()

    print(player.state())

    print(result["PUPIL"])
