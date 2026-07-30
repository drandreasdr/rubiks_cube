from dataclasses import dataclass


@dataclass(frozen=True)
class Move:
    outmost_face: object
    affected_layers: list[int]
    number_of_quarter_turns: int
