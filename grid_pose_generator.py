import numpy as np
from constants import CubeFace
import rotation_utils


def generate_grid_pose_sequence_from_move_sequence(move_sequence, initial_grid_position_map, initial_grid_rotation_matrix_map):
    """
    From a given move sequence, and a given initial pose of a Rubik's cube, generates corresponding grid data
    """

    grid_position_array_map = {}
    grid_rotation_matrix_array_map = {}

    # Start pose before the move sequence starts:
    for cubie_id in initial_grid_position_map.keys():    
        grid_position_array_map[cubie_id] = [initial_grid_position_map[cubie_id]]
        grid_rotation_matrix_array_map[cubie_id] = [initial_grid_rotation_matrix_map[cubie_id]]

    for move in move_sequence:
        previous_grid_position_array_map = {cubie_id: grid_position_array_map[cubie_id][-1] for cubie_id in grid_position_array_map.keys()}
        affected_cubie_ids = _get_cubie_ids_affected_by_move(move, previous_grid_position_array_map)

        for cubie_id in initial_grid_position_map.keys():
            grid_position, grid_rotation_matrix = _generate_grid_pose_sequence_from_move(
                move,
                cubie_id in affected_cubie_ids,
                grid_position_array_map[cubie_id][-1],
                grid_rotation_matrix_array_map[cubie_id][-1]
            )

            grid_position_array_map[cubie_id].append(grid_position)
            grid_rotation_matrix_array_map[cubie_id].append(grid_rotation_matrix)

    return grid_position_array_map, grid_rotation_matrix_array_map


def _generate_grid_pose_sequence_from_move(move, is_affected_by_move, start_position_integer, start_rotation_matrix_integer):
    if is_affected_by_move:
        move_rotation_matrix_integer = rotation_utils.convert_move_to_integer_rotation_matrix(move.number_of_quarter_turns, move.outmost_face)
    else:
        move_rotation_matrix_integer = np.eye(3, dtype=int)
    
    grid_position = move_rotation_matrix_integer @ start_position_integer
    grid_rotation_matrix = move_rotation_matrix_integer @ start_rotation_matrix_integer

    return grid_position, grid_rotation_matrix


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
