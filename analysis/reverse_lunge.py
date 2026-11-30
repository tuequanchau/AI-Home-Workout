
from .angle_calculation import get_joint_angle
from .exercise_utils import average, make_result
from .feedback import get_feedback

class ReverseLungeCounter:

    def __init__(
        self,
        min_visibility=0.5,
        bottom_angle=110,
        standing_angle=155
    ):
        self.min_visibility = min_visibility
        self.bottom_angle = bottom_angle
        self.standing_angle = standing_angle

        self.reps = 0
        self.state = "STANDING"

    def reset(self):
        self.reps = 0
        self.state = "STANDING"

    def update(self, landmarks):

        left_angle = get_joint_angle(
            landmarks, 23, 25, 27,
            self.min_visibility
        )

        right_angle = get_joint_angle(
            landmarks, 24, 26, 28,
            self.min_visibility
        )

        angle = average([
            left_angle, right_angle
        ])

        if angle is None:
            return make_result(
                "Reverse Lunge",
                self.reps,
                self.state,
                "Không nhận diện được đầu gối.",
                False
            )

        if self.state == "STANDING":
            if angle <= self.bottom_angle:
                self.state = "LOWERED"

        elif self.state == "LOWERED":
            if angle >= self.standing_angle:
                self.reps += 1
                self.state = "STANDING"

        feedback = (
            "Đang hạ người. Giữ thân người ổn định."
            if self.state == "LOWERED"
            else "Trở về tư thế đứng để hoàn thành chu kỳ."
        )
        feedback = get_feedback(
    "reverse_lunge",
    self.state,
    valid=True,
    angle=angle
)
  
        return make_result(
            "Reverse Lunge",
            self.reps,
            self.state,
            feedback,
            angle=round(angle, 2),
            left_angle=left_angle,
            right_angle=right_angle
        )
