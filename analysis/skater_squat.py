
from .exercise_utils import average, make_result
from .angle_calculation import get_joint_angle
from .feedback import get_feedback

class SkaterSquatCounter:

    def __init__(
        self,
        min_visibility=0.5,
        bottom_angle=105,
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

        angle = average([left_angle, right_angle])

        if angle is None:
            return make_result(
                "Skater Squat",
                self.reps,
                self.state,
                "Không nhận diện được góc đầu gối.",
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
            "Đang hạ người, hãy giữ thăng bằng."
            if self.state == "LOWERED"
            else "Giữ tư thế đứng ổn định."
        )
        feedback = get_feedback(
    "skater_squat",
    self.state,
    valid=True,
    angle=angle
)

        return make_result(
            "Skater Squat",
            self.reps,
            self.state,
            feedback,
            angle=round(angle, 2),
            left_angle=left_angle,
            right_angle=right_angle
        )
