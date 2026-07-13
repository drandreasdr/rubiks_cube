import ursina

COLORS = {
    'W': ursina.color.white,
    'Y': ursina.color.yellow,
    'R': ursina.color.red,
    'O': ursina.color.orange,
    'G': ursina.color.green,
    'B': ursina.color.blue,
    '-': ursina.color.black,  # for internal faces
}


def create_cube(face_colors, parent):

    # The order is UDFBRL:
    face_data = [
        ((0, 0.5, 0), (90, 0, 0), face_colors[0]),
        ((0, -0.5, 0), (-90, 0, 0), face_colors[1]),
        ((0.5, 0, 0), (0, -90, 0), face_colors[2]),
        ((-0.5, 0, 0), (0, 90, 0), face_colors[3]),
        ((0, 0, 0.5), (0, 180, 0), face_colors[4]),
        ((0, 0, -0.5), (0, 0, 0), face_colors[5]),
    ]
    
    cube = ursina.Entity(position=(0, 0, 0), parent=parent)
    
    for offset, rotation, color_key in face_data:
        print(f"Creating face with color: {color_key} -> {COLORS[color_key]}")
        ursina.Entity(
            parent=cube,
            model='quad',
            position=offset,
            rotation=rotation,
            color=COLORS[color_key],
            scale=(1, 1, 1),
        )
    
    return cube


def create_axis_helper(length=2, thickness=0.03, parent=None):
    """Create RGB coordinate axes: X=red, Y=green, Z=blue."""
    ursina.Entity(model='cube', color=ursina.color.red,
                  scale=(length, thickness, thickness), position=(length / 2, 0, 0), parent=parent)
    ursina.Entity(model='cube', color=ursina.color.green,
                  scale=(thickness, length, thickness), position=(0, length / 2, 0), parent=parent)
    ursina.Entity(model='cube', color=ursina.color.blue,
                  scale=(thickness, thickness, length), position=(0, 0, length / 2), parent=parent)
    ursina.Entity(model='cube', color=ursina.color.red,
                  scale=(0.1, 0.1, 0.1), position=(length, 0, 0), parent=parent)
    ursina.Entity(model='cube', color=ursina.color.green,
                  scale=(0.1, 0.1, 0.1), position=(0, length, 0), parent=parent)
    ursina.Entity(model='cube', color=ursina.color.blue,
                  scale=(0.1, 0.1, 0.1), position=(0, 0, length), parent=parent)