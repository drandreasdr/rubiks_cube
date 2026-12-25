The idea is to have a "cube group" class that keeps track of the group of cubes making up a rubiks cube
Each cube is just a Panda3D rendering object pre-set with colors etc.
Separate structures keep track of which cube is which.

# Conventions
The xyz coordinate system uses Panda's default:
+x points to the right
+y points forward
+z points up

Cube start configuration follows conventions:
U: white (+z)
D: yellow (-z)
F: green (-y)
B: blue (+y)
R: red (+x)
L: orange (-x)

#U:+z:W, D:-z:Y, F:-y:G, B:+y:B, R:+x:R, L:-x:O
