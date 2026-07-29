"""
HBC Animation Runtime Context

Version:
    HBC v0.2.6.3.4


Purpose:

Provide animation runtime state.

Responsible for:

- Frame control
- FPS
- Duration
- Loop
- Playback state


"""


class AnimationRuntime:

    def __init__(self, fps=30, duration=0):

        # Animation FPS

        self.fps = fps

        # Total frames

        self.duration = duration

        # Current frame

        self.current_frame = 0

        # Playback state

        self.playing = False

        # Loop mode

        self.loop = True

    # --------------------------------
    # Playback Control
    # --------------------------------

    def play(self):

        self.playing = True

    def pause(self):

        self.playing = False

    def stop(self):

        self.playing = False

        self.current_frame = 0

    # --------------------------------
    # Frame Control
    # --------------------------------

    def seek(self, frame):
        """
        Jump to frame
        """

        self.current_frame = frame

    def update(self, frames=1):
        """
        Advance animation

        frames:
            frame count
        """

        if not self.playing:

            return

        self.current_frame += frames

        if self.current_frame >= self.duration:

            if self.loop:

                self.current_frame = self.current_frame % self.duration

            else:

                self.current_frame = self.duration

                self.pause()

    # --------------------------------
    # Time conversion
    # --------------------------------

    def time_seconds(self):
        """
        Current time in seconds
        """

        return self.current_frame / self.fps

    def __repr__(self):

        return (
            "AnimationRuntime("
            f"frame={self.current_frame}, "
            f"fps={self.fps}, "
            f"duration={self.duration}, "
            f"playing={self.playing}"
            ")"
        )
