import ursina_utils

#U:+y:W, D:-y:Y, F:+z:G, B:-z:B, R:+x:R, L:-x:O
#U:OK, D:OK, F:NOTOKCOLORSFLIPPED, B:NOTOKCOLORSFLIPPED, R:NOTOKCOLORSROTATED, L:NOTOKCOLORSROTATED


class Cubie:
    """Represents a single cubie. Stores an ursina entity for rendering, and abstracts away ursina-specific details.
    face_colors: A string of length 6, that maps cubie face U, D, F, B, R, L, respectively, to its color (one of W, Y, G, B, R, O).
                 For instance, the green/white edge cubie has face_colors "W-G---".
    """

    def __init__(self, position, face_colors, ursina_parent):
        self.position = position
        self.orientation = (0, 0, 0)
        self.face_colors = face_colors

        assert isinstance(self.face_colors, str), "face_colors must be a string"
        assert len(self.face_colors) == 6, "face_colors must be length 6"
        assert all(c in 'WYGBRO-' for c in self.face_colors), "face_colors must only contain W, Y, G, B, R, O or -"

        self.ursina_entity = ursina_utils.create_cube(face_colors=self.face_colors, parent=ursina_parent)
        
        self.update_pose(self.position, self.orientation)

    def update_pose(self, position, orientation):
        self.position = position
        self.orientation = orientation
        ursina_utils.update_entity_pose(self.ursina_entity, position, orientation)

class CubeGroup:
    def __init__(self, parent):
        self.parent = parent
        self.cubes = {}
        self.create_cubes()

    def create_cubes(self):
        d = ursina_utils.CUBIE_HALF_SIZE * 2 * 1.01
        self.cubes["cube_0_0_0"] = Cubie(position=(0, 0, 0), face_colors="------", ursina_parent=self.parent)
        # Cross:
        self.cubes["cube_0_p1_0"] = Cubie(position=(0, d, 0), face_colors="W-----", ursina_parent=self.parent)
        self.cubes["cube_0_m1_0"] = Cubie(position=(0, -d, 0), face_colors="-Y----", ursina_parent=self.parent)
        self.cubes["cube_0_0_p1"] = Cubie(position=(0, 0, d), face_colors="----G-", ursina_parent=self.parent)
        self.cubes["cube_0_0_m1"] = Cubie(position=(0, 0, -d), face_colors="-----B", ursina_parent=self.parent)
        self.cubes["cube_p1_0_0"] = Cubie(position=(d, 0, 0), face_colors="--R---", ursina_parent=self.parent)
        self.cubes["cube_m1_0_0"] = Cubie(position=(-d, 0, 0), face_colors="---O--", ursina_parent=self.parent)
        # Edges:
        self.cubes["cube_p1_p1_0"] = Cubie(position=(d, d, 0), face_colors="W-R---", ursina_parent=self.parent)
        self.cubes["cube_p1_m1_0"] = Cubie(position=(d, -d, 0), face_colors="-YR---", ursina_parent=self.parent)
        self.cubes["cube_m1_p1_0"] = Cubie(position=(-d, d, 0), face_colors="W--O--", ursina_parent=self.parent)
        self.cubes["cube_m1_m1_0"] = Cubie(position=(-d, -d, 0), face_colors="-Y-O--", ursina_parent=self.parent)
        self.cubes["cube_0_p1_p1"] = Cubie(position=(0, d, d), face_colors="W---G-", ursina_parent=self.parent)
        self.cubes["cube_0_p1_m1"] = Cubie(position=(0, d, -d), face_colors="W----B", ursina_parent=self.parent)
        self.cubes["cube_0_m1_p1"] = Cubie(position=(0, -d, d), face_colors="-Y--G-", ursina_parent=self.parent)
        self.cubes["cube_0_m1_m1"] = Cubie(position=(0, -d, -d), face_colors="-Y---B", ursina_parent=self.parent)
        self.cubes["cube_p1_0_p1"] = Cubie(position=(d, 0, d), face_colors="--R-G-", ursina_parent=self.parent)
        self.cubes["cube_p1_0_m1"] = Cubie(position=(d, 0, -d), face_colors="--R--B", ursina_parent=self.parent)
        self.cubes["cube_m1_0_p1"] = Cubie(position=(-d, 0, d), face_colors="---OG-", ursina_parent=self.parent)
        self.cubes["cube_m1_0_m1"] = Cubie(position=(-d, 0, -d), face_colors="---O-B", ursina_parent=self.parent)
        # Corners:
        self.cubes["cube_p1_p1_p1"] = Cubie(position=(d, d, d), face_colors="W-R-G-", ursina_parent=self.parent)
        self.cubes["cube_p1_p1_m1"] = Cubie(position=(d, d, -d), face_colors="W-R--B", ursina_parent=self.parent)
        self.cubes["cube_p1_m1_p1"] = Cubie(position=(d, -d, d), face_colors="-YR-G-", ursina_parent=self.parent)
        self.cubes["cube_p1_m1_m1"] = Cubie(position=(d, -d, -d), face_colors="-YR--B", ursina_parent=self.parent)
        self.cubes["cube_m1_p1_p1"] = Cubie(position=(-d, d, d), face_colors="W--OG-", ursina_parent=self.parent)
        self.cubes["cube_m1_p1_m1"] = Cubie(position=(-d, d, -d), face_colors="W--O-B", ursina_parent=self.parent)
        self.cubes["cube_m1_m1_p1"] = Cubie(position=(-d, -d, d), face_colors="-Y-OG-", ursina_parent=self.parent)
        self.cubes["cube_m1_m1_m1"] = Cubie(position=(-d, -d, -d), face_colors="-Y-O-B", ursina_parent=self.parent)

