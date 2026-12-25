import panda3d_utils
import numpy as np
from scipy.spatial.transform import Rotation as R
from constants import CUBIE_DISTANCE_UNIT

class RubiksCube:
    """
    This class represents a Rubik's Cube, and manages the pose and visuals for all cubies
    face_colors_string_map: Each value is a string of length 6, that maps cubie face U, D, F, B, R, L, respectively, to its color (one of W, Y, G, B, R, O).
        For instance, the green/white edge cubie has face_colors "W-G---".
    """
    def __init__(self, parent):
        self.parent = parent
        self.cubie_node_map = {}
        self.face_colors_string_map = {}
        self.grid_position_map = {}
        self.grid_rotation_matrix_map = {}

        cubie_specs = (
            ("cube_0_0_0", (0, 0, 0), "------"),
            ("cube_0_0_p1", (0, 0, 1), "W-----"),
            ("cube_0_0_m1", (0, 0, -1), "-Y----"),
            ("cube_0_m1_0", (0, -1, 0), "--G---"),
            ("cube_0_p1_0", (0, 1, 0), "---B--"),
            ("cube_p1_0_0", (1, 0, 0), "----R-"),
            ("cube_m1_0_0", (-1, 0, 0), "-----O"),
            ("cube_p1_0_p1", (1, 0, 1), "W---R-"),
            ("cube_p1_0_m1", (1, 0, -1), "-Y--R-"),
            ("cube_m1_0_p1", (-1, 0, 1), "W----O"),
            ("cube_m1_0_m1", (-1, 0, -1), "-Y---O"),
            ("cube_0_m1_p1", (0, -1, 1), "W-G---"),
            ("cube_0_p1_p1", (0, 1, 1), "W--B--"),
            ("cube_0_m1_m1", (0, -1, -1), "-YG---"),
            ("cube_0_p1_m1", (0, 1, -1), "-Y-B--"),
            ("cube_p1_m1_0", (1, -1, 0), "--G-R-"),
            ("cube_p1_p1_0", (1, 1, 0), "---BR-"),
            ("cube_m1_m1_0", (-1, -1, 0), "--G--O"),
            ("cube_m1_p1_0", (-1, 1, 0), "---B-O"),
            ("cube_p1_m1_p1", (1, -1, 1), "W-G-R-"),
            ("cube_p1_p1_p1", (1, 1, 1), "W--BR-"),
            ("cube_p1_m1_m1", (1, -1, -1), "-YG-R-"),
            ("cube_p1_p1_m1", (1, 1, -1), "-Y-BR-"),
            ("cube_m1_m1_p1", (-1, -1, 1), "W-G--O"),
            ("cube_m1_p1_p1", (-1, 1, 1), "W--B-O"),
            ("cube_m1_m1_m1", (-1, -1, -1), "-YG--O"),
            ("cube_m1_p1_m1", (-1, 1, -1), "-Y-B-O"),
        )

        for cubie_id, position, face_colors in cubie_specs:
            # Validate face colors:
            assert isinstance(face_colors, str), "face_colors must be a string"
            assert len(face_colors) == 6, "face_colors must be length 6"
            assert all(c in 'WYGBRO-' for c in face_colors), "face_colors must only contain W, Y, G, B, R, O or -"

            self.face_colors_string_map[cubie_id] = face_colors
            self.cubie_node_map[cubie_id] = panda3d_utils.create_cube(
                face_colors=face_colors, parent=self.parent, name=cubie_id
            )

            # Initialize pose:
            self.update_grid_and_render_pose(
                cubie_id, np.array(position, dtype=int), np.eye(3, dtype=int)
            )

    def update_grid_and_render_pose(self, cubie_id, new_grid_position, new_grid_rotation_matrix):
        """Commit an exact grid pose and update the corresponding cubie node."""
        self.grid_position_map[cubie_id] = np.array(new_grid_position, copy=True)
        self.grid_rotation_matrix_map[cubie_id] = np.array(new_grid_rotation_matrix, copy=True)
        self.update_render_pose(cubie_id, new_grid_position, R.from_matrix(new_grid_rotation_matrix))

    def update_render_pose(self, cubie_id, position, rotation):
        """
        Set an animated pose from a grid-unit position and a SciPy Rotation.
        The stored grid pose remains unchanged until update_grid_and_render_pose.
        """
        node = self.cubie_node_map[cubie_id]
        node.setPos(*(float(value) * CUBIE_DISTANCE_UNIT for value in position))
        node.setQuat(panda3d_utils.to_panda_quaternion(rotation))
