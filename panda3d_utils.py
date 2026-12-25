"""Geometry and quaternion conversion at the Panda3D rendering boundary."""

from panda3d.core import (
    Geom, GeomNode, GeomTriangles, GeomVertexData, GeomVertexFormat,
    GeomVertexWriter, LineSegs, Quat,
)

from constants import CUBIE_HALF_SIZE


COLORS = {
    'W': (1, 1, 1, 1),
    'Y': (1, 1, 0, 1),
    'G': (0, 0.7, 0, 1),
    'B': (0, 0.2, 1, 1),
    'R': (1, 0, 0, 1),
    'O': (1, 0.45, 0, 1),
    '-': (0, 0, 0, 1),
}

# UDFBRL; each face is counterclockwise when viewed from outside.
FACE_CORNERS = (
    ((-1, -1, 1), (1, -1, 1), (1, 1, 1), (-1, 1, 1)),
    ((-1, 1, -1), (1, 1, -1), (1, -1, -1), (-1, -1, -1)),
    ((-1, -1, -1), (1, -1, -1), (1, -1, 1), (-1, -1, 1)),
    ((1, 1, -1), (-1, 1, -1), (-1, 1, 1), (1, 1, 1)),
    ((1, -1, -1), (1, 1, -1), (1, 1, 1), (1, -1, 1)),
    ((-1, 1, -1), (-1, -1, -1), (-1, -1, 1), (-1, 1, 1)),
)


def to_panda_quaternion(rotation):
    """Convert a SciPy Rotation (xyzw) to a Panda quaternion (wxyz)."""
    x, y, z, w = rotation.as_quat()
    return Quat(float(w), float(x), float(y), float(z))


def create_cube(face_colors, parent, name="cubie"):
    """Attach one cubie node with six vertex-colored faces in UDFBRL order."""
    if len(face_colors) != 6 or any(color not in COLORS for color in face_colors):
        raise ValueError("face_colors must contain six WYGBRO- characters in UDFBRL order")

    data = GeomVertexData(name, GeomVertexFormat.getV3cp(), Geom.UHStatic)
    data.setNumRows(24)
    vertices = GeomVertexWriter(data, "vertex")
    colors = GeomVertexWriter(data, "color")
    triangles = GeomTriangles(Geom.UHStatic)
    for face_index, (corners, color) in enumerate(zip(FACE_CORNERS, face_colors)):
        for corner in corners:
            vertices.addData3f(*(value * CUBIE_HALF_SIZE for value in corner))
            colors.addData4f(*COLORS[color])
        start = face_index * 4
        triangles.addVertices(start, start + 1, start + 2)
        triangles.addVertices(start, start + 2, start + 3)

    geometry = Geom(data)
    geometry.addPrimitive(triangles)
    node = GeomNode(name)
    node.addGeom(geometry)
    cubie = parent.attachNewNode(node)
    cubie.setLightOff()
    return cubie


def create_axis_helper(parent):
    """Create fixed positive axes: X red, Y green, Z blue."""
    lines = LineSegs("axes")
    lines.setThickness(3)
    for axis, color in zip(((2, 0, 0), (0, 2, 0), (0, 0, 2)),
                           ((1, 0, 0, 1), (0, 1, 0, 1), (0, 0, 1, 1))):
        lines.setColor(*color)
        lines.moveTo(0, 0, 0)
        lines.drawTo(*axis)
    return parent.attachNewNode(lines.create())
