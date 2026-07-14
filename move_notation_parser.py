import re


VALID_MOVE_RE = re.compile(r"^([UDFBLRMESxyzudfblr])([2']?)$")


class Move:
    def __init__(self, top_face, quarter_turns, affected_layers):
        self.top_face = top_face
        self.quarter_turns = quarter_turns
        self.affected_layers = affected_layers

    def __repr__(self):
        return f"Move(top_face={self.top_face}, quarter_turns={self.quarter_turns}, affected_layers={self.affected_layers})"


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
            top_face = face
            affected_layers = [0]
        elif face in {"u", "d", "f", "b", "r", "l"}:
            top_face = face.upper()
            affected_layers = [0, 1]
        elif face in {"M", "E", "S"}:
            if face == "M":
                top_face = "L"
            elif face == "E":
                top_face = "D"
            elif face == "S":
                top_face = "F"
            affected_layers = [1]
        elif face in {"x", "y", "z"}:
            if face == "x":
                top_face = "R"
            elif face == "y":
                top_face = "U"
            elif face == "z":
                top_face = "F"
            affected_layers = [0, 1, 2]
        else:
            raise ValueError(f"unsupported move face: {face}")

        if modifier == "'":
            quarter_turns = -1
        elif modifier == "2":
            quarter_turns = 2
        else:
            quarter_turns = 1

        parsed_move = Move(
            top_face=top_face,
            quarter_turns=quarter_turns,
            affected_layers=affected_layers,
        )
        parsed_moves.append(parsed_move)

    print(f"Parsed {len(parsed_moves)} moves:")
    for move in parsed_moves:
        print(f"  {move}")
    return parsed_moves


if __name__ == "__main__":
    parse_move_notation("r U R' U' r' F R F'")