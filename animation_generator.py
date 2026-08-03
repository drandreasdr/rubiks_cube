import numpy as np
from animation_data import AnimationData
import ursina_utils
import rotation_utils


def generate_animation_data_from_move_sequence(move_sequence, grid_position_array_map, grid_rotation_matrix_array_map, frames_per_move):
    """
    From a given move sequence, and a given initial pose of a Rubik's cube, generates corresponding animation data
    """

    position_buffer = {cubie_id: [] for cubie_id in grid_position_array_map.keys()}
    euler_angles_buffer = {cubie_id: [] for cubie_id in grid_position_array_map.keys()}

    for move_index, move in enumerate(move_sequence):
        for cubie_id in grid_position_array_map.keys():
            start_position_integer = grid_position_array_map[cubie_id][move_index]
            start_rotation_matrix_integer = grid_rotation_matrix_array_map[cubie_id][move_index]
            end_rotation_matrix_integer = grid_rotation_matrix_array_map[cubie_id][move_index + 1]
            is_last_move = move_index == len(move_sequence) - 1
            is_affected_by_move = not np.array_equal(start_rotation_matrix_integer, end_rotation_matrix_integer)
            ursina_position, ursina_euler_angles = _generate_animation_data_from_move(
                move,
                is_affected_by_move,
                start_position_integer,
                start_rotation_matrix_integer,
                frames_per_move,
                include_final_pose=is_last_move,
            )

            position_buffer[cubie_id].extend(ursina_position)
            euler_angles_buffer[cubie_id].extend(ursina_euler_angles)

    # Convert buffers to AnimationData objects
    animation_data_map = {}
    for cubie_id in position_buffer.keys():
        animation_data_map[cubie_id] = AnimationData(
            ursina_position=position_buffer[cubie_id],
            ursina_euler_angles=euler_angles_buffer[cubie_id],
        )

    return animation_data_map


def _generate_animation_data_from_move(move, is_affected_by_move, start_position_integer, start_rotation_matrix_integer, frames_per_move, include_final_pose):
    start_position_float = start_position_integer.astype(float)
    start_rotation_matrix_float = start_rotation_matrix_integer.astype(float)

    ursina_position = []
    ursina_euler_angles = []

    final_angle = np.pi / 2 * move.number_of_quarter_turns if is_affected_by_move else 0.0
    rotation_angles = np.linspace(
        0.0,
        final_angle,
        num=frames_per_move,
        endpoint=include_final_pose,
    )

    for rotation_angle in rotation_angles:
        rotation_matrix_float = rotation_utils.convert_move_to_float_rotation_matrix(rotation_angle, move.outmost_face)
        
        position = rotation_matrix_float @ start_position_float
        ursina_position.append(ursina_utils.convert_to_ursina_position(position))

        rotation_matrix = rotation_matrix_float @ start_rotation_matrix_float
        ursina_euler_angles.append(ursina_utils.convert_to_ursina_euler_angles(rotation_matrix))

    return ursina_position, ursina_euler_angles
