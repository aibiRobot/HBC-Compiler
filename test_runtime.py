from transform.runtime import AnimationRuntime

runtime = AnimationRuntime(fps=30, duration=90)


print(runtime)


runtime.play()


for i in range(5):

    runtime.update()

    print(runtime, "time:", runtime.time_seconds())
