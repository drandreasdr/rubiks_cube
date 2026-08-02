import numpy as np
from constants import CubeFace

def convert_move_to_integer_rotation_matrix(number_of_quarter_turns, outmost_face):
    # Construct rotation matrix based on the number of quarter turns:
    number_of_quarter_turns = number_of_quarter_turns % 4
    sin_value = [0, 1, 0, -1][number_of_quarter_turns]
    cos_value = [1, 0, -1, 0][number_of_quarter_turns]
    rotation_matrix_2d = np.array([[cos_value, -sin_value],
                                   [sin_value, cos_value]], dtype=int)
    
    rotation_matrix_3d = _convert_2d_rotation_matrix_to_3d(rotation_matrix_2d, outmost_face, dtype=int)
    
    return rotation_matrix_3d


def convert_move_to_float_rotation_matrix(rotation_angle, outmost_face):
    # Construct rotation matrix based on the rotation angle:
    sin_value = np.sin(rotation_angle)
    cos_value = np.cos(rotation_angle)
    rotation_matrix_2d = np.array([[cos_value, -sin_value],
                                   [sin_value, cos_value]], dtype=float)

    rotation_matrix_3d = _convert_2d_rotation_matrix_to_3d(rotation_matrix_2d, outmost_face, dtype=float)
    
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
