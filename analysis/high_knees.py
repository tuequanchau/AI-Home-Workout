
from .landmark_utils import get_point_2d
from .exercise_utils import make_result
from .feedback import get_feedback
class HighKneesCounter:

    def __init__(self, min_visibility=0.5,
                 lift_threshold=0.04):

        self.min_visibility = min_visibility
        self.lift_threshold = lift_threshold

        self.reps = 0
        self.left_lifted = False
        self.right_lifted = False
        self.state = "READY"

    def reset(self):
        self.reps = 0
        self.left_lifted = False
        self.right_lifted = False
        self.state = "READY"

    def update(self, landmarks):

        left_hip = get_point_2d(
            landmarks, 23, self.min_visibility
        )

        right_hip = get_point_2d(
            landmarks, 24, self.min_visibility
        )

        left_knee = get_point_2d(
            landmarks, 25, self.min_visibility
        )

        right_knee = get_point_2d(
            landmarks, 26, self.min_visibility
        )

        if any(p is None for p in [
            left_hip, right_hip,
            left_knee, right_knee
        ]):
            return make_result(
                "High Knees", self.reps, self.state,
                "Không nhận diện rõ hông hoặc đầu gối.",
                False
            )

        left_up = (
            left_knee[1]
            < left_hip[1] - self.lift_threshold
        )

        right_up = (
            right_knee[1]
            < right_hip[1] - self.lift_threshold
        )

        if left_up and not self.left_lifted:
            self.reps += 1

        if right_up and not self.right_lifted:
            self.reps += 1

        self.left_lifted = left_up
        self.right_lifted = right_up

        if left_up or right_up:
            self.state = "KNEE_UP"
            feedback = "Tiếp tục nâng gối luân phiên."
        else:
            self.state = "READY"
            feedback = "Hãy nâng đầu gối lên cao hơn."
        feedback = get_feedback(
    "high_knees",
    self.state,
    valid=True
)

        return make_result(
            "High Knees",
            self.reps,
            self.state,
            feedback,
            left_knee_up=left_up,
            right_knee_up=right_up
        )

