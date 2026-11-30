
from .angle_calculation import get_joint_angle
from .exercise_utils import average, make_result


class LegRaiseCounter:

    def __init__(
        self,
        min_visibility=0.5,
        raised_angle=110,
        lowered_angle=155
    ):
        self.min_visibility = min_visibility
        self.raised_angle = raised_angle
        self.lowered_angle = lowered_angle

        self.reps = 0
        self.state = "LOWERED"

    def reset(self):
        self.reps = 0
        self.state = "LOWERED"

    def update(self, landmarks):

        left_angle = get_joint_angle(
            landmarks, 11, 23, 25,
            self.min_visibility
        )

        right_angle = get_joint_angle(
            landmarks, 12, 24, 26,
            self.min_visibility
        )

        angle = average([left_angle, right_angle])

        if angle is None:
            return make_result(
                "Leg Raise",
                self.reps,
                self.state,
                "Không nhận diện được vai, hông hoặc đầu gối.",
                False
            )

        if self.state == "LOWERED":
            if angle <= self.raised_angle:
                self.state = "RAISED"

        elif self.state == "RAISED":
            if angle >= self.lowered_angle:
                self.reps += 1
                self.state = "LOWERED"

        feedback = (
            "Đã nâng chân. Hãy hạ chân có kiểm soát."
            if self.state == "RAISED"
            else "Tiếp tục nâng chân."
        )

        return make_result(
            "Leg Raise",
            self.reps,
            self.state,
            feedback,
            angle=round(angle, 2)
        )
