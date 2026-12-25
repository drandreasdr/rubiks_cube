from dataclasses import dataclass

from scipy.spatial.transform import Rotation


@dataclass(frozen=True)
class AnimationData:
    positions: list[tuple[float, float, float]]
    rotations: list[Rotation]
