from runtime.loader import RuntimeLoader

from runtime.evaluator import KeyframeEvaluator

loader = RuntimeLoader()


clip = loader.load("blink.hbcanim")


track = clip.tracks[0]


evaluator = KeyframeEvaluator()


for frame in range(0, 13, 3):

    value = evaluator.evaluate(track, frame)

    print("Frame:", frame, "Value:", value)
