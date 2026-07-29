"""
HBC Animation Player

Version:
    HBC v0.2.8.5


Runtime animation controller


"""

from runtime.clock import AnimationClock


from runtime.evaluator import KeyframeEvaluator


from runtime.resolver import TransformResolver


class AnimationPlayer:

    def __init__(self, clip):

        self.clip = clip

        self.clock = AnimationClock(fps=clip.metadata.get("fps", 30), duration=self.get_duration())

        self.evaluator = KeyframeEvaluator()

        self.resolver = TransformResolver()

        self.transforms = {}

    def get_duration(self):

        duration = 0

        for track in self.clip.tracks:

            if len(track.keyframes):

                duration = max(duration, track.keyframes[-1].frame)

        return duration

    def play(self):

        self.clock.play()

    def pause(self):

        self.clock.pause()

    def stop(self):

        self.clock.stop()

    def update(self, delta_ms):

        self.clock.update(delta_ms)

        frame = self.clock.frame()

        for track in self.clip.tracks:

            value = self.evaluator.evaluate(track, frame)

            if value is None:

                continue

            #
            # Example:
            #
            # EYE.position
            #

            if track.property == "position":

                matrix = self.resolver.resolve({"position": value})

                self.transforms[track.target] = matrix

    def get_transform(self, target):

        return self.transforms.get(target)

    def __repr__(self):

        return "AnimationPlayer(" f"frame={self.clock.frame()}" ")"
