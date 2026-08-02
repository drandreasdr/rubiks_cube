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