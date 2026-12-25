"""Panda3D viewer for the backend-independent puzzle and animation code."""

from direct.showbase.ShowBase import ShowBase

import animation_generator
import grid_pose_generator
import move_notation_parser
import panda3d_utils
from rubiks_cube import RubiksCube


scramble_string = "U D U R D R' U' D' R U R' D' U'"
solve_string = "U D R U' R' D U R D' R' U' D' U'"
frames_per_second = 30
seconds_per_move = 0.5


class RubiksCubeApp(ShowBase):
    def __init__(self):
        super().__init__()
        self.disableMouse()
        self.setBackgroundColor(0.1, 0.15, 0.2)
        self.camera.setPos(7, -11, 7)
        self.camera.lookAt(0, 0, 0)
        self.accept("escape", self.userExit)

        self.scene = self.render.attachNewNode("rubiks_cube")
        self.cube = RubiksCube(self.scene)
        panda3d_utils.create_axis_helper(self.scene)
        self.frames_per_move = max(1, round(frames_per_second * seconds_per_move))

        scramble_sequence = move_notation_parser.parse_move_notation(scramble_string)
        solve_sequence = move_notation_parser.parse_move_notation(solve_string)
        scramble_positions, scramble_rotations = grid_pose_generator.generate_grid_pose_sequence_from_move_sequence(
            scramble_sequence, self.cube.grid_position_map, self.cube.grid_rotation_matrix_map
        )
        initial_positions = {key: values[-1] for key, values in scramble_positions.items()}
        initial_rotations = {key: values[-1] for key, values in scramble_rotations.items()}
        self.grid_positions, self.grid_rotations = grid_pose_generator.generate_grid_pose_sequence_from_move_sequence(
            solve_sequence, initial_positions, initial_rotations
        )
        self.animation = animation_generator.generate_animation_data_from_move_sequence(
            solve_sequence, self.grid_positions, self.grid_rotations, self.frames_per_move
        )
        self.max_frames = max(len(data.positions) for data in self.animation.values())
        self.frame_index = 0
        self.start_delay = 1.5
        self._show_frame(0)
        self.taskMgr.add(self._update_animation, "play_cube_animation")

    def _show_frame(self, frame_index):
        # Commit exact puzzle state at each move boundary; intermediate frames
        # update rendering only. This also handles the final and empty sequences.
        if frame_index % self.frames_per_move == 0:
            move_index = frame_index // self.frames_per_move
            for cubie_id in self.animation:
                self.cube.update_grid_and_render_pose(
                    cubie_id, self.grid_positions[cubie_id][move_index],
                    self.grid_rotations[cubie_id][move_index],
                )
        else:
            for cubie_id, data in self.animation.items():
                self.cube.update_render_pose(
                    cubie_id, data.positions[frame_index], data.rotations[frame_index]
                )

    def _update_animation(self, task):
        elapsed = max(0.0, task.time - self.start_delay)
        target_frame = min(int(elapsed * frames_per_second), self.max_frames - 1)
        while self.frame_index < target_frame:
            self.frame_index += 1
            self._show_frame(self.frame_index)
        return task.done if self.frame_index == self.max_frames - 1 else task.cont


if __name__ == "__main__":
    RubiksCubeApp().run()
