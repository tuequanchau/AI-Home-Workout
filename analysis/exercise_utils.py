
from .angle_calculation import (
    calculate_angle,
    calculate_midpoint,
    get_joint_angle,
    get_distance_between
)

from .landmark_utils import get_point_2d


def average(values):
    """Tính trung bình các giá trị hợp lệ."""

    valid = [value for value in values if value is not None]

    if not valid:
        return None

    return sum(valid) / len(valid)


def get_midpoint(landmarks, index_a, index_b,
                 min_visibility=0.5):
    """Tính trung điểm của hai landmark."""

    point_a = get_point_2d(
        landmarks, index_a, min_visibility
    )

    point_b = get_point_2d(
        landmarks, index_b, min_visibility
    )

    return calculate_midpoint(point_a, point_b)


def get_body_alignment(landmarks, min_visibility=0.5):
    """
    Tính góc vai - hông - mắt cá chân.
    Phù hợp nhất khi camera nhìn ngang.
    """

    shoulder = get_midpoint(
        landmarks, 11, 12, min_visibility
    )

    hip = get_midpoint(
        landmarks, 23, 24, min_visibility
    )

    ankle = get_midpoint(
        landmarks, 27, 28, min_visibility
    )

    if shoulder is None or hip is None or ankle is None:
        return None

    return calculate_angle(shoulder, hip, ankle)


def make_result(exercise, reps, state, feedback,
                valid=True, **extra):
    """Chuẩn hóa kết quả trả về cho giao diện."""

    result = {
        "exercise": exercise,
        "reps": reps,
        "state": state,
        "feedback": feedback,
        "valid": valid
    }

    result.update(extra)

    return result
