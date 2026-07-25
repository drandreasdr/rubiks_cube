import ursina_utils
import numpy as np
from scipy.spatial.transform import Rotation as R

CUBIE_DISTANCE_UNIT = ursina_utils.CUBIE_HALF_SIZE * 2 * 1.02


class Cubie:
    """Represents a single cubie. Stores an ursina entity for rendering, and abstracts away ursina-specific details.
    face_colors: A string of length 6, that maps cubie face U, D, F, B, R, L, respectively, to its color (one of W, Y, G, B, R, O).
                 For instance, the green/white edge cubie has face_colors "W-G---".
    """

    def __init__(self, face_colors, ursina_parent):
        self.face_colors = face_colors

        assert isinstance(self.face_colors, str), "face_colors must be a string"
        assert len(self.face_colors) == 6, "face_colors must be length 6"
        assert all(c in 'WYGBRO-' for c in self.face_colors), "face_colors must only contain W, Y, G, B, R, O or -"

        self.ursina_entity = ursina_utils.create_cube(face_colors=self.face_colors, parent=ursina_parent)

    def update_pose(self, position_ursina, euler_angles_ursina):
        """
        Update the cubie's position and orientation in 3D space.
        :param position_ursina: A numpy array representing the cubie's position in left-handed ursina coordinates.
        :param euler_angles_ursina: A numpy array representing the cubie's orientation as Euler angles in left-handed ursina coordinates.
        """
        ursina_utils.update_entity_pose(self.ursina_entity, position_ursina, euler_angles_ursina)

class RubiksCube:
    """
    Represents a Rubik's Cube as a collection of Cubie objects.
    This class is for managing the pose and visuals for all cubies.
    """
    def __init__(self, parent):
        self.parent = parent
        self.cubies = {}
        self.grid_positions = {}
        self.grid_orientations = {}
        self.cubes = self.cubies
        self.create_cubes()

    def create_cubes(self):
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
            cubie = Cubie(face_colors, self.parent)
            position_array = np.array(position, dtype=float)*CUBIE_DISTANCE_UNIT
            self.cubies[cubie_id] = cubie
            self.grid_positions[cubie_id] = position_array
            self.grid_orientations[cubie_id] = np.eye(3, dtype=float)  # Default orientation: unit rotation matrix
            
            dummy_orientation = np.array([0, 0, 0], dtype=float)

            self.cubies[cubie_id].update_pose(self.grid_positions[cubie_id],
                                              dummy_orientation)



