import ursina_utils

#U:+y:W, D:-y:Y, F:+z:G, B:-z:B, R:+x:R, L:-x:O
#U:OK, D:OK, F:OK, B:OK, R:NOTOK, L:NOTOK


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
        self.ursina_entity.position = position
        self.ursina_entity.rotation = orientation

class CubeGroup:
    def __init__(self, parent):
        self.parent = parent
        self.cubes = {}
        self.create_cubes()

    def create_cubes(self):
        self.cubes["cube_0_0_0"] = Cubie(position=(0, 0, 0), face_colors="------", ursina_parent=self.parent)
        # Cross:
        self.cubes["cube_0_p1_0"] = Cubie(position=(0, 1.5, 0), face_colors="W-----", ursina_parent=self.parent)
        self.cubes["cube_0_m1_0"] = Cubie(position=(0, -1.5, 0), face_colors="-Y----", ursina_parent=self.parent)
        self.cubes["cube_0_0_p1"] = Cubie(position=(0, 0, 1.5), face_colors="----G-", ursina_parent=self.parent)
        self.cubes["cube_0_0_m1"] = Cubie(position=(0, 0, -1.5), face_colors="-----B", ursina_parent=self.parent)
        self.cubes["cube_p1_0_0"] = Cubie(position=(1.5, 0, 0), face_colors="R-----", ursina_parent=self.parent)
        self.cubes["cube_m1_0_0"] = Cubie(position=(-1.5, 0, 0), face_colors="-O----", ursina_parent=self.parent)
        return
        # Edges:
        self.cubes["cube_p1_p1_0"] = Cubie(position=(1.5, 1.5, 0), ursina_parent=self.parent)
        self.cubes["cube_p1_m1_0"] = Cubie(position=(1.5, -1.5, 0), ursina_parent=self.parent)
        self.cubes["cube_m1_p1_0"] = Cubie(position=(-1.5, 1.5, 0), ursina_parent=self.parent)
        self.cubes["cube_m1_m1_0"] = Cubie(position=(-1.5, -1.5, 0), ursina_parent=self.parent)
        self.cubes["cube_0_p1_p1"] = Cubie(position=(0, 1.5, 1.5), ursina_parent=self.parent)
        self.cubes["cube_0_p1_m1"] = Cubie(position=(0, 1.5, -1.5), ursina_parent=self.parent)
        self.cubes["cube_0_m1_p1"] = Cubie(position=(0, -1.5, 1.5), ursina_parent=self.parent)
        self.cubes["cube_0_m1_m1"] = Cubie(position=(0, -1.5, -1.5), ursina_parent=self.parent)
        self.cubes["cube_p1_0_p1"] = Cubie(position=(1.5, 0, 1.5), ursina_parent=self.parent)
        self.cubes["cube_p1_0_m1"] = Cubie(position=(1.5, 0, -1.5), ursina_parent=self.parent)
        self.cubes["cube_m1_0_p1"] = Cubie(position=(-1.5, 0, 1.5), ursina_parent=self.parent)
        self.cubes["cube_m1_0_m1"] = Cubie(position=(-1.5, 0, -1.5), ursina_parent=self.parent)
        # Corners:
        self.cubes["cube_p1_p1_p1"] = Cubie(position=(1.5, 1.5, 1.5), ursina_parent=self.parent)
        self.cubes["cube_p1_p1_m1"] = Cubie(position=(1.5, 1.5, -1.5), ursina_parent=self.parent)
        self.cubes["cube_p1_m1_p1"] = Cubie(position=(1.5, -1.5, 1.5), ursina_parent=self.parent)
        self.cubes["cube_p1_m1_m1"] = Cubie(position=(1.5, -1.5, -1.5), ursina_parent=self.parent)
        self.cubes["cube_m1_p1_p1"] = Cubie(position=(-1.5, 1.5, 1.5), ursina_parent=self.parent)
        self.cubes["cube_m1_p1_m1"] = Cubie(position=(-1.5, 1.5, -1.5), ursina_parent=self.parent)
        self.cubes["cube_m1_m1_p1"] = Cubie(position=(-1.5, -1.5, 1.5), ursina_parent=self.parent)
        self.cubes["cube_m1_m1_m1"] = Cubie(position=(-1.5, -1.5, -1.5), ursina_parent=self.parent)

