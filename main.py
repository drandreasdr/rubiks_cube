import ursina
from ursina.shaders import lit_with_shadows_shader

app = ursina.Ursina()

box = ursina.Entity(
    model='cube',
    color=ursina.color.red,
    position=(0, 0, 2),
    shader=lit_with_shadows_shader,
    rotation=(0, 0, 0),
)

sun = ursina.DirectionalLight(shadows=True, intensity=0.8)
sun.look_at(ursina.Vec3(1, -1, -1))
ambient = ursina.AmbientLight(color=ursina.color.rgb(90, 90, 90))

ursina.camera.position = (3, 2, -6)
ursina.camera.look_at(box)

def update():
    if ursina.mouse.left:  # drag with left mouse button
        box.rotation_y += ursina.mouse.velocity.x * 100
        box.rotation_x += ursina.mouse.velocity.y * 100

app.run()