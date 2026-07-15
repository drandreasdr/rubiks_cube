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

    def update_pose(self, position, orientation):
        """
        Update the cubie's position and orientation in 3D space.
        :param position: A numpy array representing the cubie's position in normalized integer coordinates, i.e. the number of cubie units away from the center of the Rubik's cube (-1, 0, or 1)
        :param orientation: A 3D numpy array representing the cubie's orientation as a unit vector that represents the outward normal direction of the cubie's top face.
        """
        transformed_position = position * CUBIE_DISTANCE_UNIT

        direction = np.asarray(orientation, dtype=float)
        direction = direction / np.linalg.norm(direction)

        # TODO figure this out. Probably make a coordinate transformation utils module to sort this out. Also, perhaps this transformation shouldn't happen here but rather
        # perhaps the animator will pre-compute the arc motion and push it right in here. I may want to have two update methods perhaps? One that takes this normalized unit input,
        # and one that directly inputs whatever ursina expects. Although the ursina_utils module should convert from right-handed to left-handed coordinates

        # Convert the direction vector to a rotation matrix and then to Euler angles.
        reference_vector = np.array([0.0, 1.0, 0.0], dtype=float)
        dot_product = np.dot(reference_vector, direction)
        cross_product = np.cross(reference_vector, direction)

        if np.linalg.norm(cross_product) < 1e-12:
            if dot_product < 0:
                rotation = R.from_rotvec(np.pi * np.array([1.0, 0.0, 0.0]))
            else:
                rotation = R.identity()
        else:
            axis = cross_product / np.linalg.norm(cross_product)
            angle = np.arctan2(np.linalg.norm(cross_product), dot_product)
            rotation = R.from_rotvec(axis * angle)

        euler_angles = rotation.as_euler('xyz', degrees=True)
        transformed_orientation = np.array([euler_angles[0], euler_angles[1], -euler_angles[2]], dtype=float)

        ursina_utils.update_entity_pose(self.ursina_entity, transformed_position, transformed_orientation)

class CubeGroup:
    def __init__(self, parent):
        self.parent = parent
        self.cubies = {}
        self.positions = {}
        self.orientations = {}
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
            position_array = np.array(position, dtype=float)
            self.cubies[cubie_id] = cubie
            self.positions[cubie_id] = position_array
            self.orientations[cubie_id] = np.array([0, 1, 0], dtype=float)  # Default orientation: top face pointing up

            self.cubies[cubie_id].update_pose(position=self.positions[cubie_id],
                                              orientation=self.orientations[cubie_id])



