"""
HBC Animation Clock

Version:
    HBC v0.2.8.1


Animation time controller


"""


class AnimationClock:

    def __init__(self, fps=30, duration=0):

        self.fps = fps

        self.duration = duration

        self.time_ms = 0

        self.current_frame = 0

        self.playing = False

        self.loop = True

    def play(self):

        self.playing = True

    def pause(self):

        self.playing = False

    def stop(self):

        self.playing = False

        self.time_ms = 0

        self.current_frame = 0

    def update(self, delta_ms):

        if not self.playing:

            return

        self.time_ms += delta_ms

        #
        # ms -> frame
        #

        frame_time = 1000 / self.fps

        self.current_frame = int(self.time_ms / frame_time)

        #
        # duration loop

        #

        if self.current_frame >= self.duration:

            if self.loop:

                self.time_ms = 0

                self.current_frame = 0

            else:

                self.current_frame = self.duration - 1

                self.playing = False

    def frame(self):

        return self.current_frame

    def time(self):

        return self.time_ms

    def __repr__(self):

        return "AnimationClock(" f"fps={self.fps}, " f"time={self.time_ms}ms, " f"frame={self.current_frame}" ")"
