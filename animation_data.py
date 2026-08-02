import numpy as np
from dataclasses import dataclass


@dataclass(frozen=True)
class AnimationData:
    ursina_position: list[tuple[float, float, float]]
    ursina_euler_angles: list[tuple[float, float, float]]