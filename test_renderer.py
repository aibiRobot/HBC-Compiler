from compiler.eir.binary.hbc_loader import HBCLoader

from compiler.renderer.framebuffer import FrameBuffer

from compiler.renderer.renderer import Renderer

# =========================
# Load HBC
# =========================


loader = HBCLoader()


project = loader.load("eye.hbc")


print("===================")

print("HBC Loaded")

print("===================")


print("Nodes:", len(project.nodes))


# =========================
# FrameBuffer
# =========================


framebuffer = FrameBuffer(project.width, project.height)


# =========================
# Renderer
# =========================


renderer = Renderer(framebuffer)


renderer.render(project)


# =========================
# Save Image
# =========================


framebuffer.save("eye_preview.png")


print("===================")

print("Render Finished")

print("Output: eye_preview.png")

print("===================")
