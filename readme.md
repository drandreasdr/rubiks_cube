The idea is to have a "cube group" class that keeps track of the group of cubes making up a rubiks cube
Each cube is just an ursina object pre-set with colors etc.
Separate structures keep track of which cube is which

# Conventions
The xyz coordinate system uses the alignment that is most common in 3D graphics:
+x points to the right
+y points up
+z points toward the viewer (i.e. the viewer looks in the direction -z)

Cube start configuration follows conventions:
U: white (+y)
D: yellow (-y)
F: green (+z)
B: blue (-z)
R: red (+x)
L: orange (-x)

#U:+y:W, D:-y:Y, F:+z:G, B:-z:B, R:+x:R, L:-x:O
