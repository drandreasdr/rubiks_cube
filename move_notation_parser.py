import re
import move_data
from constants import CubeFace


VALID_MOVE_RE = re.compile(r"^([UDFBLRMESxyzudfblr])([2']?)$")


def parse_move_notation(notation):
    """Parse a Rubik's cube move notation string.

    The parser validates that each space-separated token is a supported move
    token, then classifies it as a face move, wide move, slice move, or cube
    rotation. Each parsed token is printed to stdout and returned as a list of
    Move objects.
    """
    if not isinstance(notation, str):
        raise TypeError("notation must be a string")

    notation = notation.strip()
    if not notation:
        raise ValueError("notation cannot be empty")

    tokens = notation.split()
    if not tokens:
        raise ValueError("notation must contain at least one move")

    parsed_moves = []

    for token in tokens:
        match = VALID_MOVE_RE.fullmatch(token)
        if not match:
            raise ValueError(f"invalid move token: {token}")

        face = match.group(1)
        modifier = match.group(2)

        if face in {"U", "D", "F", "B", "R", "L"}:
            outmost_face = CubeFace[face]
            affected_layers = [0]
        elif face in {"u", "d", "f", "b", "r", "l"}:
            outmost_face = CubeFace[face.upper()]
            affected_layers = [0, 1]
        elif face in {"M", "E", "S"}:
            if face == "M":
                outmost_face = CubeFace.L
            elif face == "E":
                outmost_face = CubeFace.D
            elif face == "S":
                outmost_face = CubeFace.F
            affected_layers = [1]
        elif face in {"x", "y", "z"}:
            if face == "x":
                outmost_face = CubeFace.R
            elif face == "y":
                outmost_face = CubeFace.U
            elif face == "z":
                outmost_face = CubeFace.F
            affected_layers = [0, 1, 2]
        else:
            raise ValueError(f"unsupported move face: {face}")

        if modifier == "'":
            number_of_quarter_turns = -1
        elif modifier == "2":
            number_of_quarter_turns = 2
        else:
            number_of_quarter_turns = 1

        parsed_move = move_data.Move(
            outmost_face=outmost_face,
            affected_layers=affected_layers,
            number_of_quarter_turns=number_of_quarter_turns
        )
        parsed_moves.append(parsed_move)

    print(f"Parsed {len(parsed_moves)} moves:")
    for move in parsed_moves:
        print(f"  {move}")
    return parsed_moves


if __name__ == "__main__":
    parse_move_notation("r U R' U' r' F R F'")