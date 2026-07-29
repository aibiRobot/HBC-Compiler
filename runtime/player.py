"""
HBC Animation Player

Version:
    HBC v0.2.8.6.1


Runtime animation controller

Features:
    - Animation Clock
    - Keyframe Evaluation
    - Multi Property Transform
    - Per Layer Transform Instance

"""

from runtime.clock import AnimationClock


from runtime.evaluator import KeyframeEvaluator


from runtime.layer_transform import LayerTransformInstance


class AnimationPlayer:

    def __init__(self, clip):

        self.clip = clip

        #
        # Animation Clock
        #

        self.clock = AnimationClock(fps=self.get_fps(), duration=self.get_duration())

        #
        # Keyframe Evaluator
        #

        self.evaluator = KeyframeEvaluator()

        #
        # Layer Transform Storage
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

        self.transforms = {}

    # -------------------------------------------------
    # Animation Information
    # -------------------------------------------------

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

    # -------------------------------------------------
    # Layer Transform
    # -------------------------------------------------

    def get_layer_transform(self, layer_id):

        if layer_id not in self.layer_transforms:

            self.layer_transforms[layer_id] = LayerTransformInstance(layer_id)

        return self.layer_transforms[layer_id]

    # -------------------------------------------------
    # Control
    # -------------------------------------------------

    def play(self):

        self.clock.play()

    def pause(self):

        self.clock.pause()

    def stop(self):

        self.clock.stop()

        self.transforms.clear()

    # -------------------------------------------------
    # Runtime Update
    # -------------------------------------------------

    def update(self, delta_ms):

        #
        # Update clock
        #

        self.clock.update(delta_ms)

        frame = self.clock.frame()

        #
        # Collect properties
        #
        # {
        #   layer:
        #       {
        #          position:[],
        #          scale:[],
        #          rotation:
        #       }
        # }
        #

        layer_properties = {}

        for track in self.clip.tracks:

            value = self.evaluator.evaluate(track, frame)

            if value is None:

                continue

            target = track.target

            if target not in layer_properties:

                layer_properties[target] = {}

            layer_properties[target][track.property] = value

        #
        # Update each layer
        #

        for layer_id, properties in layer_properties.items():

            layer = self.get_layer_transform(layer_id)

            matrix = layer.update(properties)

            self.transforms[layer_id] = matrix

    # -------------------------------------------------
    # Query
    # -------------------------------------------------

    def get_transform(self, layer_id):

        return self.transforms.get(layer_id, None)

    def get_layer_state(self, layer_id):

        layer = self.layer_transforms.get(layer_id)

        if layer:

            return layer.state

        return None

    def current_frame(self):

        return self.clock.frame()

    def __repr__(self):

        return "AnimationPlayer(" f"frame={self.current_frame()}, " f"layers={len(self.layer_transforms)}" ")"
