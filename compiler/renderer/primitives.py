from PIL import ImageDraw


def draw_ellipse(framebuffer, cx, cy, radius, color):

    print("DRAW ELLIPSE:", cx, cy, radius, color)

    draw = ImageDraw.Draw(framebuffer.buffer)

    bbox = [cx - radius, cy - radius, cx + radius, cy + radius]

    draw.ellipse(bbox, fill=color)
