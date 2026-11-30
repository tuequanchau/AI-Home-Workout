
from .exercise_utils import (
    get_body_alignment,
    make_result
)
from .feedback import get_feedback

class SingleLegRomanianDeadliftCounter:

    def __init__(
        self,
        min_visibility=0.5,
        down_angle=135,
        standing_angle=160
    ):
        self.min_visibility = min_visibility
        self.down_angle = down_angle
        self.standing_angle = standing_angle

        self.reps = 0
        self.state = "STANDING"

    def reset(self):
        self.reps = 0
        self.state = "STANDING"

    def update(self, landmarks):

        angle = get_body_alignment(
            landmarks, self.min_visibility
        )

        if angle is None:
            return make_result(
                "Single-Leg Romanian Deadlift",
                self.reps,
                self.state,
                "Không nhận diện đủ vai, hông và mắt cá chân.",
                False
            )

        if self.state == "STANDING":
            if angle <= self.down_angle:
                self.state = "HINGING"

        elif self.state == "HINGING":
            if angle >= self.standing_angle:
                self.reps += 1
                self.state = "STANDING"

        feedback = (
            "Giữ thăng bằng và kiểm soát thân người."
            if self.state == "HINGING"
            else "Giữ tư thế đứng ổn định."
        )
        feedback = get_feedback(
    "single_leg_romanian_deadlift",
    self.state,
    valid=True,
    angle=angle
)

        return make_result(
            "Single-Leg Romanian Deadlift",
            self.reps,
            self.state,
            feedback,
            angle=round(angle, 2)
        )
