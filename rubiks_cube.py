import ursina_utils
import numpy as np
from scipy.spatial.transform import Rotation as R

CUBIE_DISTANCE_UNIT = ursina_utils.CUBIE_HALF_SIZE * 2 * 1.02

class RubiksCube:
    """
    Represents a Rubik's Cube
    This class is responsible for managing the pose and visuals for all cubies.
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
            ("cube_0_p1_0", (0, 1, 0), "W-----"),
            ("cube_0_m1_0", (0, -1, 0), "-Y----"),
            ("cube_0_0_p1", (0, 0, 1), "----G-"),
            ("cube_0_0_m1", (0, 0, -1), "-----B"),
            ("cube_p1_0_0", (1, 0, 0), "--R---"),
            ("cube_m1_0_0", (-1, 0, 0), "---O--"),
            ("cube_p1_p1_0", (1, 1, 0), "W-R---"),
            ("cube_p1_m1_0", (1, -1, 0), "-YR---"),
            ("cube_m1_p1_0", (-1, 1, 0), "W--O--"),
            ("cube_m1_m1_0", (-1, -1, 0), "-Y-O--"),
            ("cube_0_p1_p1", (0, 1, 1), "W---G-"),
            ("cube_0_p1_m1", (0, 1, -1), "W----B"),
            ("cube_0_m1_p1", (0, -1, 1), "-Y--G-"),
            ("cube_0_m1_m1", (0, -1, -1), "-Y---B"),
            ("cube_p1_0_p1", (1, 0, 1), "--R-G-"),
            ("cube_p1_0_m1", (1, 0, -1), "--R--B"),
            ("cube_m1_0_p1", (-1, 0, 1), "---OG-"),
            ("cube_m1_0_m1", (-1, 0, -1), "---O-B"),
            ("cube_p1_p1_p1", (1, 1, 1), "W-R-G-"),
            ("cube_p1_p1_m1", (1, 1, -1), "W-R--B"),
            ("cube_p1_m1_p1", (1, -1, 1), "-YR-G-"),
            ("cube_p1_m1_m1", (1, -1, -1), "-YR--B"),
            ("cube_m1_p1_p1", (-1, 1, 1), "W--OG-"),
            ("cube_m1_p1_m1", (-1, 1, -1), "W--O-B"),
            ("cube_m1_m1_p1", (-1, -1, 1), "-Y-OG-"),
            ("cube_m1_m1_m1", (-1, -1, -1), "-Y-O-B"),
        )

        for cubie_id, position, face_colors in cubie_specs:
            # Validate face colors:
            assert isinstance(face_colors, str), "face_colors must be a string"
            assert len(face_colors) == 6, "face_colors must be length 6"
            assert all(c in 'WYGBRO-' for c in face_colors), "face_colors must only contain W, Y, G, B, R, O or -"

            # Create ursina entity:
            self.ursina_entity_map[cubie_id] = ursina_utils.create_cube(face_colors=face_colors, parent=self.parent)

            # Initialize pose:
            self.grid_position_map[cubie_id] = np.array(position, dtype=float)*CUBIE_DISTANCE_UNIT
            self.grid_rotation_matrix_map[cubie_id] = np.eye(3, dtype=float)
            dummy_orientation = np.array([0, 0, 0], dtype=float)
            ursina_position = ursina_utils.convert_to_ursina_position(self.grid_position_map[cubie_id])
            self.ursina_entity_map[cubie_id].position = ursina_position
            self.ursina_entity_map[cubie_id].orientation = dummy_orientation

    def update_pose(self, cubie_id, ursina_position, ursina_euler_angles):
        self.ursina_entity_map[cubie_id].position = ursina_position
        self.ursina_entity_map[cubie_id].orientation = ursina_euler_angles