from runtime.loader import RuntimeLoader

from runtime.player import AnimationPlayer

loader = RuntimeLoader()


clip = loader.load("blink.hbcanim")


player = AnimationPlayer(clip)


player.play()


print("Initial:", player)


for i in range(5):

    player.update(33)

    print()

    print("Frame:", player.current_frame())

    print("Player:", player)

    print("Matrix:")

    print(player.get_transform("EYE_LID_TOP"))

    print("State:")

    print(player.get_layer_state("EYE_LID_TOP"))
