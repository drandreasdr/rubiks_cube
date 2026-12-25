import numpy as np
from scipy.spatial.transform import Rotation

from animation_data import AnimationData
import rotation_utils


def generate_animation_data_from_move_sequence(move_sequence, grid_position_array_map,
                                               grid_rotation_matrix_array_map, frames_per_move):
    """Sample moves over frames_per_move intervals, including the final pose.

    Frame i plays at i / frames_per_second. Move boundaries occur exactly at
    multiples of frames_per_move, with no duplicate boundary frames.
    """
    if frames_per_move < 1:
        raise ValueError("frames_per_move must be at least 1")

    animation_data_map = {}
    for cubie_id, grid_positions in grid_position_array_map.items():
        positions = []
        rotations = []
        grid_rotations = grid_rotation_matrix_array_map[cubie_id]
        for move_index, move in enumerate(move_sequence):
            start_position = np.asarray(grid_positions[move_index], dtype=float)
            start_rotation = Rotation.from_matrix(grid_rotations[move_index])
            affected = not np.array_equal(grid_rotations[move_index], grid_rotations[move_index + 1])
            final_angle = np.pi / 2 * move.number_of_quarter_turns if affected else 0.0
            for frame in range(frames_per_move):
                move_rotation = rotation_utils.convert_move_to_rotation(
                    final_angle * frame / frames_per_move, move.outmost_face
                )
                positions.append(tuple(move_rotation.apply(start_position)))
                rotations.append(move_rotation * start_rotation)

        # An empty move sequence still has one frame showing the start pose.
        positions.append(tuple(float(value) for value in grid_positions[-1]))
        rotations.append(Rotation.from_matrix(grid_rotations[-1]))
        animation_data_map[cubie_id] = AnimationData(positions, rotations)

    return animation_data_map
