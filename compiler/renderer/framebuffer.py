from PIL import Image


class FrameBuffer:

    def __init__(self, width, height):

        self.width = width
        self.height = height

        # RGB framebuffer
        self.buffer = Image.new("RGB", (width, height), (0, 0, 0))

    def clear(self, color=(0, 0, 0)):

        self.buffer = Image.new("RGB", (self.width, self.height), color)

    def save(self, filename):

        self.buffer.save(filename)
