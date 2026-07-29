"""
HBC Animation Player

Version:
    HBC v0.2.6.4.2


Responsible for:

- Playing AnimationClip
- Updating Runtime
- Resolving Frame State


Pipeline:

AnimationClip

      |

AnimationRuntime

      |

AnimatedTransformResolver

      |

World Matrix


"""

from .runtime import AnimationRuntime
from .animated_resolver import AnimatedTransformResolver


class AnimationPlayer:

    def __init__(self):

        self.clip = None

        self.runtime = None

        self.resolver = AnimatedTransformResolver()

        self.root = None

    # --------------------------------
    # Load Clip
    # --------------------------------

    def load(self, clip, root):

        self.clip = clip

        self.root = root

        self.runtime = AnimationRuntime(fps=clip.fps, duration=clip.duration)

    # --------------------------------
    # Playback
    # --------------------------------

    def play(self):

        if self.runtime:

            self.runtime.play()

    def pause(self):

        if self.runtime:

            self.runtime.pause()

    def stop(self):

        if self.runtime:

            self.runtime.stop()

    # --------------------------------
    # Update
    # --------------------------------

    def update(self, frames=1):

        if not self.runtime:

            return None

        self.runtime.update(frames)

        return self.resolve()

    # --------------------------------
    # Resolve current frame
    # --------------------------------

    def resolve(self):

        return self.resolver.resolve(self.root, self.runtime.current_frame)

    # --------------------------------
    # Seek
    # --------------------------------

    def seek(self, frame):

        self.runtime.seek(frame)

    # --------------------------------
    # Debug
    # --------------------------------

    def state(self):

        return {
            "clip": self.clip.name if self.clip else None,
            "frame": self.runtime.current_frame if self.runtime else 0,
            "playing": self.runtime.playing if self.runtime else False,
        }
