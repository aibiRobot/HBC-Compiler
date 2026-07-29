"""
HBC Animation Player

Version:
    HBC v0.2.8.7.1


Runtime animation controller


Features:

    - Animation Clock
    - Keyframe Evaluation
    - Multi Property Transform
    - Layer Transform Instance
    - Runtime Layer Binding


"""

from runtime.clock import AnimationClock


from runtime.evaluator import KeyframeEvaluator


from runtime.layer_transform import LayerTransformInstance


from runtime.binding import LayerBindingManager


class AnimationPlayer:

    def __init__(self, clip):

        self.clip = clip

        #
        # Animation clock
        #

        self.clock = AnimationClock(fps=self.get_fps(), duration=self.get_duration())

        #
        # Keyframe evaluator
        #

        self.evaluator = KeyframeEvaluator()

        #
        # Layer binding
        #

        self.layer_tree = None

        self.binding_manager = None

        #
        # Runtime layer transform instances
        #
        # {
        #   layer_id:
        #       LayerTransformInstance
        # }
        #

        self.layer_transforms = {}

        #
        # Matrix cache
        #
        # {
        #   layer_id:
        #       Matrix2D
        # }
        #

        self.transforms = {}

    # --------------------------------------------------
    # Animation Info
    # --------------------------------------------------

    def get_fps(self):

        if hasattr(self.clip, "metadata"):

            return self.clip.metadata.get("fps", 30)

        return 30

    def get_duration(self):

        duration = 0

        for track in self.clip.tracks:

            if len(track.keyframes) > 0:

                duration = max(duration, track.keyframes[-1].frame)

        return duration

    # --------------------------------------------------
    # Layer Binding
    # --------------------------------------------------

    def bind_layers(self, layer_tree):
        """
        Bind Animation Track target
        to Runtime LayerNode

        """

        self.layer_tree = layer_tree

        self.binding_manager = LayerBindingManager(layer_tree)

        self.binding_manager.build(self.clip.tracks)

    # --------------------------------------------------
    # Layer Transform Instance
    # --------------------------------------------------

    def get_layer_transform(self, layer_id):

        if layer_id not in self.layer_transforms:

            self.layer_transforms[layer_id] = LayerTransformInstance(layer_id)

        return self.layer_transforms[layer_id]

    # --------------------------------------------------
    # Control
    # --------------------------------------------------

    def play(self):

        self.clock.play()

    def pause(self):

        self.clock.pause()

    def stop(self):

        self.clock.stop()

        self.transforms.clear()

        self.layer_transforms.clear()

    # --------------------------------------------------
    # Update
    # --------------------------------------------------

    def update(self, delta_ms):

        #
        # Update time
        #

        self.clock.update(delta_ms)

        frame = self.clock.frame()

        #
        # Collect properties
        #
        # {
        #   layer_id:
        #   {
        #       position:[x,y],
        #       scale:[sx,sy],
        #       rotation:r,
        #       opacity:o
        #   }
        # }
        #

        layer_properties = {}

        for track in self.clip.tracks:

            value = self.evaluator.evaluate(track, frame)

            if value is None:

                continue

            target = track.target

            #
            # Layer Binding
            #

            layer = None

            if self.binding_manager:

                layer = self.binding_manager.resolve(target)

                if layer is None:

                    continue

                layer_id = layer.layer_id

            else:

                #
                # Backward compatibility
                #

                layer_id = target

            if layer_id not in layer_properties:

                layer_properties[layer_id] = {}

            layer_properties[layer_id][track.property] = value

        #
        # Resolve every layer transform
        #

        for layer_id, properties in layer_properties.items():

            instance = self.get_layer_transform(layer_id)

            matrix = instance.update(properties)

            self.transforms[layer_id] = matrix

    # --------------------------------------------------
    # Query
    # --------------------------------------------------

    def get_transform(self, layer_id):

        return self.transforms.get(layer_id, None)

    def get_layer_state(self, layer_id):

        instance = self.layer_transforms.get(layer_id)

        if instance:

            return instance.state

        return None

    def current_frame(self):

        return self.clock.frame()

    def __repr__(self):

        return "AnimationPlayer(" f"frame={self.current_frame()}, " f"layers={len(self.layer_transforms)}" ")"
