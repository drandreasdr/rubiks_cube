from enum import Enum, auto

class CubeFace(Enum):
    """Enum for the six faces of a Rubik's Cube."""
    U = auto()
    D = auto()
    L = auto()
    R = auto()
    F = auto()
    B = auto()

NUMBER_OF_ANIMATION_FRAMES_PER_MOVE = 30