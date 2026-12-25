"""Right-handed move rotations, independent of the rendering backend."""

import numpy as np
from scipy.spatial.transform import Rotation

from constants import FACE_NORMALS


def convert_move_to_rotation(rotation_angle, outmost_face):
    """Positive move angles are clockwise looking at the face from outside."""
    normal = np.asarray(FACE_NORMALS[outmost_face], dtype=float)
    return Rotation.from_rotvec(-rotation_angle * normal)


def convert_move_to_integer_rotation_matrix(number_of_quarter_turns, outmost_face):
    angle = (number_of_quarter_turns % 4) * np.pi / 2
    return np.rint(convert_move_to_rotation(angle, outmost_face).as_matrix()).astype(int)


def convert_move_to_float_rotation_matrix(rotation_angle, outmost_face):
    return convert_move_to_rotation(rotation_angle, outmost_face).as_matrix()
