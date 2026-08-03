import math
import ursina
from ursina.shaders import lit_with_shadows_shader
import ursina_utils
import rubiks_cube
import animation_generator
import move_notation_parser
import grid_pose_generator

# Input:
scramble_string = "U D U"
solve_string = "U' D' U'"
frames_per_second = 30
seconds_per_move = 2.0

frames_per_move = max(1, int(frames_per_second * seconds_per_move))
seconds_per_frame = 1.0 / frames_per_second

app = ursina.Ursina()

# Create a parent entity to hold all cubes
scene = ursina.Entity()

# Prepare Rubik's cube:
rubiks_cube = rubiks_cube.RubiksCube(scene)

scramble_sequence = move_notation_parser.parse_move_notation(scramble_string)
solve_sequence = move_notation_parser.parse_move_notation(solve_string)

# Generate scramble sequence, and set its final pose as start pose for the solve sequence:
scramble_grid_position_array_map, scramble_grid_rotation_matrix_array_map = grid_pose_generator.generate_grid_pose_sequence_from_move_sequence(scramble_sequence,
                                                                                                                                               rubiks_cube.grid_position_map,
                                                                                                                                               rubiks_cube.grid_rotation_matrix_map)
last_scramble_grid_position_map = {cubie_id: grid_position_array[-1] for cubie_id, grid_position_array in scramble_grid_position_array_map.items()} 
last_scramble_grid_rotation_matrix_map = {cubie_id: grid_rotation_matrix_array[-1] for cubie_id, grid_rotation_matrix_array in scramble_grid_rotation_matrix_array_map.items()}


solve_grid_position_array_map, solve_grid_rotation_matrix_array_map = grid_pose_generator.generate_grid_pose_sequence_from_move_sequence(solve_sequence,
                                                                                                                                         last_scramble_grid_position_map,
                                                                                                                                         last_scramble_grid_rotation_matrix_map)

animation_data_map = animation_generator.generate_animation_data_from_move_sequence(solve_sequence,
                                                                                    solve_grid_position_array_map,
                                                                                    solve_grid_rotation_matrix_array_map,
                                                                                    frames_per_move)

# Visualization:
ursina_utils.create_axis_helper(scene)
sun = ursina.PointLight(shadows=True, intensity=0.8, position=(5, 5, -5), range=20)
ambient = ursina.AmbientLight(color=ursina.color.rgb(180, 180, 180))
ursina.camera.position = (0, 0, -20)
ursina.camera.look_at(ursina.Vec3(0, 0, 0))

# rotate whole grid as a group
rotation = 0
wave_time = 0

animation_frame_index = 0
animation_time = 0.0
animation_start_delay = 1.5  # seconds to wait before starting move animations
max_frames = max(len(animation_data.ursina_position) for animation_data in animation_data_map.values())


def update_pose_from_animation_frame(frame_index):
    for cubie_id, animation_data in animation_data_map.items():
        rubiks_cube.update_only_ursina_pose(
            cubie_id,
            animation_data.ursina_position[frame_index],
            animation_data.ursina_euler_angles[frame_index],
        )


# Show the first frame immediately.
update_pose_from_animation_frame(0)


def update():
    global rotation, wave_time, animation_frame_index, animation_time, animation_start_delay
    rotation += ursina.time.dt * 20
    wave_time += ursina.time.dt * 2.5

    scene.rotation_y = 0 #rotation
    scene.rotation_x = -30 # 16 * math.sin(wave_time)
    scene.rotation_z = 0# 8 * math.sin(wave_time * 0.7)
    #scene.rotation_y = rotation
    #scene.rotation_x = 16 * math.sin(wave_time)
    #scene.rotation_z = 8 * math.sin(wave_time * 0.7)

    # Delay the start of move animations by `animation_start_delay` seconds,
    # while still updating scene rotation.
    if animation_start_delay > 0:
        animation_start_delay -= ursina.time.dt
        if animation_start_delay < 0:
            animation_start_delay = 0
        return

    animation_time += ursina.time.dt
    while animation_time >= seconds_per_frame and animation_frame_index < max_frames - 1:
        animation_time -= seconds_per_frame
        animation_frame_index += 1
        update_pose_from_animation_frame(animation_frame_index)


def input(key):
    if key == 'escape':
        ursina.application.quit()

app.run()