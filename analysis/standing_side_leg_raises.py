
from .angle_calculation import get_distance_between
from .landmark_utils import get_point_2d
from .exercise_utils import make_result
from .feedback import get_feedback

class StandingSideLegRaisesCounter:

    def __init__(
        self,
        min_visibility=0.5,
        open_ratio=0.8,
        closed_ratio=0.35
    ):
        self.min_visibility = min_visibility
        self.open_ratio = open_ratio
        self.closed_ratio = closed_ratio

        self.reps = 0
        self.left_open = False
        self.right_open = False
        self.state = "CLOSED"

    def reset(self):
        self.reps = 0
        self.left_open = False
        self.right_open = False
        self.state = "CLOSED"

    def update(self, landmarks):

        left_hip = get_point_2d(
            landmarks, 23, self.min_visibility
        )

        right_hip = get_point_2d(
            landmarks, 24, self.min_visibility
        )

        left_ankle = get_point_2d(
            landmarks, 27, self.min_visibility
        )

        right_ankle = get_point_2d(
            landmarks, 28, self.min_visibility
        )

        hip_width = get_distance_between(
            landmarks, 23, 24, self.min_visibility
        )

        if (
            any(p is None for p in [
                left_hip, right_hip,
                left_ankle, right_ankle
            ])
            or hip_width is None
            or hip_width == 0
        ):
            return make_result(
                "Standing Side Leg Raises",
                self.reps,
                self.state,
                "Không nhận diện đủ vị trí hông và mắt cá chân.",
                False
            )

        left_ratio = (
            abs(left_ankle[0] - left_hip[0]) / hip_width
        )

        right_ratio = (
            abs(right_ankle[0] - right_hip[0]) / hip_width
        )

        if self.left_open and left_ratio <= self.closed_ratio:
            self.reps += 1
            self.left_open = False
        elif left_ratio >= self.open_ratio:
            self.left_open = True

        if self.right_open and right_ratio <= self.closed_ratio:
            self.reps += 1
            self.right_open = False
        elif right_ratio >= self.open_ratio:
            self.right_open = True

        if self.left_open or self.right_open:
            self.state = "OPEN"
            feedback = "Giữ thân người ổn định khi nâng chân."
        else:
            self.state = "CLOSED"
            feedback = "Tiếp tục nâng chân sang ngang."
       feedback = get_feedback(
    "standing_side_leg_raises",
    self.state,
    valid=True
)


        return make_result(
            "Standing Side Leg Raises",
            self.reps,
            self.state,
            feedback,
            left_ratio=round(left_ratio, 2),
            right_ratio=round(right_ratio, 2)
        )
