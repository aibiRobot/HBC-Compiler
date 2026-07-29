from runtime.clock import AnimationClock

clock = AnimationClock(fps=30, duration=12)


clock.play()


for i in range(10):

    clock.update(33)

    print(clock)
