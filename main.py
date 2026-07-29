import math

import ursina
from ursina.shaders import lit_with_shadows_shader
import ursina_utils
import rubiks_cube

app = ursina.Ursina()

# Create a parent entity to hold all cubes
scene = ursina.Entity()

ursina_utils.create_axis_helper(scene)
rubiks_cube = rubiks_cube.RubiksCube(scene)

sun = ursina.PointLight(shadows=True, intensity=0.8, position=(5, 5, -5), range=20)

ambient = ursina.AmbientLight(color=ursina.color.rgb(180, 180, 180))

ursina.camera.position = (0, 0, -20)
ursina.camera.look_at(ursina.Vec3(0, 0, 0))

# rotate whole grid as a group
rotation = 0
wave_time = 0


def update():
    global rotation, wave_time
    rotation += ursina.time.dt * 20
    wave_time += ursina.time.dt * 2.5

    scene.rotation_y = rotation
    scene.rotation_x = 16 * math.sin(wave_time)
    scene.rotation_z = 8 * math.sin(wave_time * 0.7)


def input(key):
    if key == 'escape':
        ursina.application.quit()

app.run()