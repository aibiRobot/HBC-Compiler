from runtime.loader import RuntimeLoader

from runtime.player import AnimationPlayer

loader = RuntimeLoader()


clip = loader.load("blink.hbcanim")


player = AnimationPlayer(clip)


player.play()


for i in range(5):

    player.update(33)

    print(player)

    matrix = player.get_transform("EYE_LID_TOP")

    print(matrix)
