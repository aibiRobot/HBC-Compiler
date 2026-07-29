"""
HBC Animated Transform Resolver

Version:
    HBC v0.2.6.3.3


Purpose:

Resolve animated transform at specific frame.


Pipeline:

Frame

 |
 v

KeyframeTrack

 |
 v

Interpolator

 |
 v

HBCTransform

 |
 v

TransformResolver

 |
 v

World Matrix


"""

from .resolver import TransformResolver


class AnimatedTransformResolver:

    def __init__(self):

        self.transform_resolver = TransformResolver()

    # ---------------------------------
    # Resolve animation frame
    # ---------------------------------

    def resolve(self, root, frame):
        """
        Resolve tree at frame
        """

        self.update_animation(root, frame)

        return self.transform_resolver.resolve(root)

    # ---------------------------------
    # Update transforms
    # ---------------------------------

    def update_animation(self, node, frame):
        """
        Apply keyframe values
        """

        if hasattr(node, "animation"):

            animation = node.animation

            #
            # Position
            #

            if "position" in animation:

                node.transform.position = animation["position"].sample(frame)

            #
            # Scale
            #

            if "scale" in animation:

                node.transform.scale = animation["scale"].sample(frame)

            #
            # Rotation
            #

            if "rotation" in animation:

                node.transform.rotation = animation["rotation"].sample(frame)

            #
            # Opacity
            #

            if "opacity" in animation:

                node.transform.opacity = animation["opacity"].sample(frame)

        #
        # Children
        #

        for child in node.children:

            self.update_animation(child, frame)
