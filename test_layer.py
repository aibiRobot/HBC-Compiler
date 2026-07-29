from transform.layer import AnimationLayer
from transform.layer_stack import AnimationLayerStack

idle = AnimationLayer("Idle", priority=0)


blink = AnimationLayer("Blink", priority=100)


stack = AnimationLayerStack()


stack.add(idle)


stack.add(blink)


print(stack)


for layer in stack.layers:

    print(layer)
