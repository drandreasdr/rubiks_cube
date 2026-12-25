import ursina_utils
import numpy as np
from scipy.spatial.transform import Rotation as R

class RubiksCube:
    """
    This class represents a Rubik's Cube, and manages the pose and visuals for all cubies
    face_colors_string_map: Each value is a string of length 6, that maps cubie face U, D, F, B, R, L, respectively, to its color (one of W, Y, G, B, R, O).
        For instance, the green/white edge cubie has face_colors "W-G---".
    """
    def __init__(self, parent):
        self.parent = parent
        self.ursina_entity_map = {}
        self.face_colors_string_map = {}
        self.grid_position_map = {}
        self.grid_rotation_matrix_map = {}

        cubie_specs = (
            ("cube_0_0_0", (0, 0, 0), "------"),
            ("cube_0_0_p1", (0, 0, 1), "W-----"),
            ("cube_0_0_m1", (0, 0, -1), "-Y----"),
            ("cube_0_m1_0", (0, -1, 0), "----G-"),
            ("cube_0_p1_0", (0, 1, 0), "-----B"),
            ("cube_p1_0_0", (1, 0, 0), "--R---"),
            ("cube_m1_0_0", (-1, 0, 0), "---O--"),
            ("cube_p1_0_p1", (1, 0, 1), "W-R---"),
            ("cube_p1_0_m1", (1, 0, -1), "-YR---"),
            ("cube_m1_0_p1", (-1, 0, 1), "W--O--"),
            ("cube_m1_0_m1", (-1, 0, -1), "-Y-O--"),
            ("cube_0_m1_p1", (0, -1, 1), "W---G-"),
            ("cube_0_p1_p1", (0, 1, 1), "W----B"),
            ("cube_0_m1_m1", (0, -1, -1), "-Y--G-"),
            ("cube_0_p1_m1", (0, 1, -1), "-Y---B"),
            ("cube_p1_m1_0", (1, -1, 0), "--R-G-"),
            ("cube_p1_p1_0", (1, 1, 0), "--R--B"),
            ("cube_m1_m1_0", (-1, -1, 0), "---OG-"),
            ("cube_m1_p1_0", (-1, 1, 0), "---O-B"),
            ("cube_p1_m1_p1", (1, -1, 1), "W-R-G-"),
            ("cube_p1_p1_p1", (1, 1, 1), "W-R--B"),
            ("cube_p1_m1_m1", (1, -1, -1), "-YR-G-"),
            ("cube_p1_p1_m1", (1, 1, -1), "-YR--B"),
            ("cube_m1_m1_p1", (-1, -1, 1), "W--OG-"),
            ("cube_m1_p1_p1", (-1, 1, 1), "W--O-B"),
            ("cube_m1_m1_m1", (-1, -1, -1), "-Y-OG-"),
            ("cube_m1_p1_m1", (-1, 1, -1), "-Y-O-B"),
        )

        for cubie_id, position, face_colors in cubie_specs:
            # Validate face colors:
            assert isinstance(face_colors, str), "face_colors must be a string"
            assert len(face_colors) == 6, "face_colors must be length 6"
            assert all(c in 'WYGBRO-' for c in face_colors), "face_colors must only contain W, Y, G, B, R, O or -"

            # Create ursina entity:
            self.ursina_entity_map[cubie_id] = ursina_utils.create_cube(face_colors=face_colors, parent=self.parent)

            # Initialize pose:
            self.update_grid_and_ursina_pose(cubie_id,
                                             np.array(position, dtype=int),
                                             np.eye(3, dtype=int))

    def update_grid_and_ursina_pose(self, cubie_id, new_grid_position, new_grid_rotation_matrix):
        """
        Update the grid pose, and set the corresponding ursina pose
        """
        self.grid_position_map[cubie_id] = new_grid_position
        self.grid_rotation_matrix_map[cubie_id] = new_grid_rotation_matrix
        self.ursina_entity_map[cubie_id].position = ursina_utils.convert_to_ursina_position(new_grid_position)
        self.ursina_entity_map[cubie_id].rotation = ursina_utils.convert_to_ursina_euler_angles(new_grid_rotation_matrix)

    def update_only_ursina_pose(self, cubie_id, ursina_position, ursina_euler_angles):
        """
        Update only the ursina pose (for animation purposes), without changing the grid pose,
        Note: Calling this function will make the grid pose inconsistent with the ursina pose until the next time update_grid_and_ursina_pose is called.
        """
        self.ursina_entity_map[cubie_id].position = ursina_position
        self.ursina_entity_map[cubie_id].rotation = ursina_euler_angles