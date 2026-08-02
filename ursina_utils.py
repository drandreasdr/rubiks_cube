import numpy as np
import ursina
from scipy.spatial.transform import Rotation as R
from constants import CUBIE_HALF_SIZE, CUBIE_DISTANCE_UNIT

# We want to use a right-oriented coordinate system, but ursina uses a left-oriented one. So we reverse the z axis,
# and make sure the utilities in this module work such that we are effectively working with a right-oriented coordinate system in the rest of the code.

COLORS = {
    'W': ursina.color.white,
    'Y': ursina.color.yellow,
    'R': ursina.color.red,
    'O': ursina.color.orange,
    'G': ursina.color.green,
    'B': ursina.color.blue,
    '-': ursina.color.black,  # for internal faces
}


def create_cube(face_colors, parent):

    # The order is UDFBRL:
    face_data = [
        ((0, CUBIE_HALF_SIZE, 0), (90, 0, 0), face_colors[0]),
        ((0, -CUBIE_HALF_SIZE, 0), (-90, 0, 0), face_colors[1]),
        ((CUBIE_HALF_SIZE, 0, 0), (0, -90, 0), face_colors[2]),
        ((-CUBIE_HALF_SIZE, 0, 0), (0, 90, 0), face_colors[3]),
        ((0, 0, -CUBIE_HALF_SIZE), (0, 0, 0), face_colors[4]),
        ((0, 0, CUBIE_HALF_SIZE), (0, 180, 0), face_colors[5]),
    ]

    face_data2 = [
        ((0, CUBIE_HALF_SIZE, 0), (90, 0, 0), "W"),
        ((0, -CUBIE_HALF_SIZE, 0), (-90, 0, 0), "Y"),
        ((CUBIE_HALF_SIZE, 0, 0), (0, -90, 0), "R"),
        ((-CUBIE_HALF_SIZE, 0, 0), (0, 90, 0), "O"),
        ((0, 0, -CUBIE_HALF_SIZE), (0, 0, 0), "G"),
        ((0, 0, CUBIE_HALF_SIZE), (0, 180, 0), "B"),
    ]
    
    cube = ursina.Entity(position=(0, 0, 0), parent=parent)
    
    for offset, rotation, color_key in face_data:
        ursina.Entity(
            parent=cube,
            model='quad',
            position=offset,
            rotation=rotation,
            color=COLORS[color_key],
            scale=(1, 1, 1),
        )
    
    return cube


def create_axis_helper(parent):
    """
    Create a right-oriented RGB coordinate axes: X=red, Y=green, Z=blue.
    """
    length = 2
    thickness = 0.03
    x_axis_color = ursina.color.rgb(0.55, 0.0, 0.0)
    y_axis_color = ursina.color.rgb(0.0, 0.47, 0.0)
    z_axis_color = ursina.color.rgb(0.0, 0.0, 0.55)

    ursina.Entity(model='cube', color=x_axis_color,
                  scale=(length, thickness, thickness), position=(length / 2, 0, 0), parent=parent)
    ursina.Entity(model='cube', color=y_axis_color,
                  scale=(thickness, length, thickness), position=(0, length / 2, 0), parent=parent)
    ursina.Entity(model='cube', color=z_axis_color,
                  scale=(thickness, thickness, length), position=(0, 0, -length / 2), parent=parent)
    ursina.Entity(model='cube', color=x_axis_color,
                  scale=(0.1, 0.1, 0.1), position=(length, 0, 0), parent=parent)
    ursina.Entity(model='cube', color=y_axis_color,
                  scale=(0.1, 0.1, 0.1), position=(0, length, 0), parent=parent)
    ursina.Entity(model='cube', color=z_axis_color,
                  scale=(0.1, 0.1, 0.1), position=(0, 0, -length), parent=parent)
    

def convert_to_ursina_position(position_right_handed):
    """
    Convert a position in a right-handed coordinate system to a position in Ursina's left-handed coordinate system.
    """
    position = np.asarray(position_right_handed, dtype=float)*CUBIE_DISTANCE_UNIT
    position[2] = -position[2]
    return tuple(position.tolist())


def convert_to_ursina_euler_angles(rotation_matrix_right_handed):
    """
    Convert a right-handed rotation matrix to left-handed Ursina Euler angles.

    Ursina uses a left-handed coordinate system with Z inverted, so we flip the
    Z axis of the rotation matrix and then extract Euler angles.
    """
    if rotation_matrix_right_handed.shape != (3, 3):
        raise ValueError("rotation_matrix_right_handed must be a 3x3 matrix")

    # Convert the right-handed rotation to the left-handed Ursina frame by flipping z
    flip_z = np.diag([1.0, 1.0, -1.0])
    ursina_matrix = flip_z @ rotation_matrix_right_handed @ flip_z

    # SciPy returns angles in radians; convert to degrees for Ursina.
    rotation = R.from_matrix(ursina_matrix)
    euler_angles = rotation.as_euler('xyz', degrees=True)
    euler_angles[2] = -euler_angles[2]  # Invert the Z rotation angle to account for left-handed system

    return tuple(euler_angles.tolist())

