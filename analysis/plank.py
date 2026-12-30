
import time

from .exercise_utils import (
    get_body_alignment,
    make_result
)
from .feedback import get_feedback
class PlankCounter:

    def __init__(
        self,
        min_visibility=0.5,
        alignment_threshold=155
    ):
        self.min_visibility = min_visibility
        self.alignment_threshold = alignment_threshold

        self.reps = 0
        self.state = "NOT_STARTED"

        self.start_time = None
        self.total_time = 0.0

    def reset(self):
        self.reps = 0
        self.state = "NOT_STARTED"
        self.start_time = None
        self.total_time = 0.0

    def update(self, landmarks):

        angle = get_body_alignment(
            landmarks, self.min_visibility
        )

        if angle is None:
            if self.start_time is not None:
                self.total_time += (
                    time.monotonic() - self.start_time
                )
                self.start_time = None

            self.state = "NOT_STARTED"

            return make_result(
                "Plank",
                0,
                self.state,
                "Không nhận diện đủ cơ thể. Hãy điều chỉnh camera.",
                False,
                duration=round(self.total_time, 2)
            )

        now = time.monotonic()

        is_correct = angle >= self.alignment_threshold

        if is_correct:

            if self.start_time is None:
                self.start_time = now

            self.state = "HOLDING"

            duration = (
                self.total_time
                + now - self.start_time
            )

            feedback = "Đang giữ tư thế Plank."

        else:

            if self.start_time is not None:
                self.total_time += now - self.start_time
                self.start_time = None

            self.state = "ADJUST_POSITION"
            duration = self.total_time

            feedback = "Hãy điều chỉnh để thân người thẳng hơn."
        feedback = get_feedback(
    "plank",
    self.state,
    valid=True,
    angle=angle
)
        

        return make_result(
            "Plank",
            0,
            self.state,
            feedback,
            angle=round(angle, 2),
            duration=round(duration, 2)
        )
