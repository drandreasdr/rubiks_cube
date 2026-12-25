from enum import Enum, auto

class CubeFace(Enum):
    """Enum for the six faces of a Rubik's Cube."""
    U = auto()
    D = auto()
    L = auto()
    R = auto()
    F = auto()
    B = auto()

CUBIE_HALF_SIZE = 0.5

CUBIE_DISTANCE_UNIT = CUBIE_HALF_SIZE * 2 * 1.02

# Outward face normals in the right-handed, Z-up coordinate system.
FACE_NORMALS = {
    CubeFace.U: (0, 0, 1),
    CubeFace.D: (0, 0, -1),
    CubeFace.F: (0, -1, 0),
    CubeFace.B: (0, 1, 0),
    CubeFace.R: (1, 0, 0),
    CubeFace.L: (-1, 0, 0),
}
