import numpy as np
from dataclasses import dataclass


@dataclass(frozen=True)
class AnimationData:
    grid_position: list[np.ndarray]
    grid_rotation_matrix: list[np.ndarray]
    ursina_position: list[tuple[float, float, float]]
    ursina_euler_angles: list[tuple[float, float, float]]