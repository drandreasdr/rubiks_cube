import move_data
import numpy as np
import constants
from constants import CubeFace
from animation_data import AnimationData
import ursina_utils


def generate_animation_data_from_move_sequence(move_sequence, grid_position_map, grid_rotation_matrix_map, frames_per_move):
    """
    From a given move sequence, and a given initial pose of a Rubik's cube, generates corresponding animation data
    """

    animation_data_map = {}

    move_index_to_affected_cubie_ids_map = {}
    for move_index, move in enumerate(move_sequence):
        affected_cubie_ids = _get_cubie_ids_affected_by_move(move, grid_position_map)
        move_index_to_affected_cubie_ids_map[move_index] = affected_cubie_ids

    for cubie_id in grid_position_map.keys():
        # Start pose for first iteration:
        start_position_integer = grid_position_map[cubie_id]
        start_rotation_matrix_integer = grid_rotation_matrix_map[cubie_id]

        grid_position_array = [start_position_integer]
        grid_rotation_matrix_array = [start_rotation_matrix_integer]
        ursina_position_array = []
        ursina_euler_angles_array = []

        for move_index, move in enumerate(move_sequence):
            is_last_move = move_index == len(move_sequence) - 1
            grid_position, grid_rotation_matrix, ursina_position, ursina_euler_angles = _generate_animation_data_from_move(
                move,
                cubie_id in move_index_to_affected_cubie_ids_map[move_index],
                start_position_integer,
                start_rotation_matrix_integer,
                frames_per_move,
                include_final_pose=is_last_move,
            )

            grid_position_array.append(grid_position)
            grid_rotation_matrix_array.append(grid_rotation_matrix)
            ursina_position_array.extend(ursina_position)
            ursina_euler_angles_array.extend(ursina_euler_angles)

            # Start pose for next iteration:
            start_position_integer = grid_position
            start_rotation_matrix_integer = grid_rotation_matrix

        animation_data_map[cubie_id] = AnimationData(
            grid_position=grid_position_array,
            grid_rotation_matrix=grid_rotation_matrix_array,
            ursina_position=ursina_position_array,
            ursina_euler_angles=ursina_euler_angles_array,
        )

    return animation_data_map


def _get_cubie_ids_affected_by_move(move, grid_position_map):
    affected_x_indices = []
    affected_y_indices = []
    affected_z_indices = []
    if move.outmost_face == CubeFace.R:
        affected_x_indices = [1 - layer for layer in move.affected_layers]
    if move.outmost_face == CubeFace.L:
        affected_x_indices = [-1 + layer for layer in move.affected_layers]
    if move.outmost_face == CubeFace.U:
        affected_y_indices = [1 - layer for layer in move.affected_layers]
    if move.outmost_face == CubeFace.D:
        affected_y_indices = [-1 + layer for layer in move.affected_layers]
    if move.outmost_face == CubeFace.F:
        affected_z_indices = [1 - layer for layer in move.affected_layers]
    if move.outmost_face == CubeFace.B:
        affected_z_indices = [-1 + layer for layer in move.affected_layers]

    if affected_x_indices:
        return [cubie_id for cubie_id, position in grid_position_map.items() if position[0] in affected_x_indices]
    if affected_y_indices:
        return [cubie_id for cubie_id, position in grid_position_map.items() if position[1] in affected_y_indices]
    if affected_z_indices:
        return [cubie_id for cubie_id, position in grid_position_map.items() if position[2] in affected_z_indices]    


def _generate_animation_data_from_move(move, is_affected_by_move, start_position_integer, start_rotation_matrix_integer, frames_per_move, include_final_pose):
    move_rotation_matrix_integer = _convert_move_to_integer_rotation_matrix(move, is_affected_by_move)
    
    start_position_float = start_position_integer.astype(float)
    start_rotation_matrix_float = start_rotation_matrix_integer.astype(float)

    grid_position = move_rotation_matrix_integer @ start_position_integer
    grid_rotation_matrix = move_rotation_matrix_integer @ start_rotation_matrix_integer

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
        rotation_matrix_float = _convert_move_to_float_rotation_matrix(move, rotation_angle)
        
        position = rotation_matrix_float @ start_position_float
        ursina_position.append(ursina_utils.convert_to_ursina_position(position))

        rotation_matrix = rotation_matrix_float @ start_rotation_matrix_float
        ursina_euler_angles.append(ursina_utils.convert_to_ursina_euler_angles(rotation_matrix))

    return grid_position, grid_rotation_matrix, ursina_position, ursina_euler_angles


def _convert_move_to_integer_rotation_matrix(move, is_affected_by_move):
    if not is_affected_by_move:
        return np.eye(3, dtype=int)
    
    # Construct rotation matrix based on the number of quarter turns:
    number_of_quarter_turns = move.number_of_quarter_turns % 4
    sin_value = [0, 1, 0, -1][number_of_quarter_turns]
    cos_value = [1, 0, -1, 0][number_of_quarter_turns]
    rotation_matrix_2d = np.array([[cos_value, -sin_value],
                                   [sin_value, cos_value]], dtype=int)
    
    rotation_matrix_3d = _convert_2d_rotation_matrix_to_3d(rotation_matrix_2d, move.outmost_face, dtype=int)
    
    return rotation_matrix_3d


def _convert_move_to_float_rotation_matrix(move, rotation_angle):
    # Construct rotation matrix based on the rotation angle:
    sin_value = np.sin(rotation_angle)
    cos_value = np.cos(rotation_angle)
    rotation_matrix_2d = np.array([[cos_value, -sin_value],
                                   [sin_value, cos_value]], dtype=float)

    rotation_matrix_3d = _convert_2d_rotation_matrix_to_3d(rotation_matrix_2d, move.outmost_face, dtype=float)
    
    return rotation_matrix_3d


def _convert_2d_rotation_matrix_to_3d(rotation_matrix_2d, outmost_face, dtype):
    # Transpose the rotation matrix (i.e. reverse the rotation direction) for the faces that are in the negative direction along their respective coordinate axis,
    # except for y, where we need to transpose for the U face but not for the D face, because of the way the y-axis is oriented in the right-handed coordinate system.
    if outmost_face in {CubeFace.U, CubeFace.B, CubeFace.L}:
        rotation_matrix_2d = rotation_matrix_2d.T

    # Construct the 3D rotation matrix based on the outmost face:
    rotation_matrix_3d = np.eye(3, dtype=dtype)
    if outmost_face in {CubeFace.R, CubeFace.L}:
        # Rotation around the x-axis:
        rotation_matrix_3d[1:3, 1:3] = rotation_matrix_2d
    elif outmost_face in {CubeFace.U, CubeFace.D}:
        # Rotation around the y-axis:
        rotation_matrix_3d[0:3:2, 0:3:2] = rotation_matrix_2d
    elif outmost_face in {CubeFace.F, CubeFace.B}:
        # Rotation around the z-axis:
        rotation_matrix_3d[0:2, 0:2] = rotation_matrix_2d

    return rotation_matrix_3d
