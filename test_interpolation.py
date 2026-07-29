from runtime.interpolation import InterpolationEngine

engine = InterpolationEngine()


modes = ["linear", "ease_in", "ease_out", "ease_in_out", "hold"]


for mode in modes:

    value = engine.interpolate(0, 100, 0.5, mode)

    print(mode, value)
