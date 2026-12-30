
from .angle_calculation import get_joint_angle
from .exercise_utils import (
    average,
    get_body_alignment,
    make_result
)
from .feedback import get_feedback

class PushUpCounter:

    def __init__(
        self,
        min_visibility=0.5,
        bottom_angle=100,
        top_angle=150,
        alignment_threshold=145
    ):
        self.min_visibility = min_visibility
        self.bottom_angle = bottom_angle
        self.top_angle = top_angle
        self.alignment_threshold = alignment_threshold

        self.reps = 0
        self.state = "TOP"

    def reset(self):
        self.reps = 0
        self.state = "TOP"

    def update(self, landmarks):

        left_elbow = get_joint_angle(
            landmarks, 11, 13, 15,
            self.min_visibility
        )

        right_elbow = get_joint_angle(
            landmarks, 12, 14, 16,
            self.min_visibility
        )

        elbow_angle = average([
            left_elbow, right_elbow
        ])

        alignment = get_body_alignment(
            landmarks, self.min_visibility
        )

        if elbow_angle is None or alignment is None:
            return make_result(
                "Push-up",
                self.reps,
                self.state,
                "Không nhận diện đủ các điểm trên cơ thể.",
                False
            )

        if self.state == "TOP":
            if elbow_angle <= self.bottom_angle:
                self.state = "BOTTOM"

        elif self.state == "BOTTOM":
            if elbow_angle >= self.top_angle:
                self.reps += 1
                self.state = "TOP"

        if alignment < self.alignment_threshold:
            feedback = "Hãy giữ thân người ổn định và thẳng hơn."
        elif self.state == "BOTTOM":
            feedback = "Tiếp tục đẩy người lên."
        else:
            feedback = "Tư thế tốt. Tiếp tục thực hiện."
        feedback = get_feedback(
    "push_up",
    self.state,
    valid=True,
    alignment=alignment
)
        

        return make_result(
            "Push-up",
            self.reps,
            self.state,
            feedback,
            elbow_angle=round(elbow_angle, 2),
            alignment=round(alignment, 2)
        )
