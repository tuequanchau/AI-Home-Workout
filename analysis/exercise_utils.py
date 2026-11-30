
from .angle_calculation import (
    calculate_angle,
    calculate_midpoint
)

from .landmark_utils import get_point_2d


# ==================================================
# 1. TÍNH GIÁ TRỊ TRUNG BÌNH
# ==================================================

def average(values):
    """
    Tính trung bình các giá trị hợp lệ.
    Dùng để tính góc trung bình hai bên cơ thể.
    """

    valid_values = [
        value for value in values
        if value is not None
    ]

    if not valid_values:
        return None

    return sum(valid_values) / len(valid_values)


# ==================================================
# 2. TÍNH TRUNG ĐIỂM HAI LANDMARK
# ==================================================

def get_midpoint(
    landmarks,
    index_a,
    index_b,
    min_visibility=0.5
):
    """
    Lấy trung điểm của hai landmark.

    Ví dụ:
    get_midpoint(landmarks, 11, 12)
    Tính trung điểm hai vai.
    """

    point_a = get_point_2d(
        landmarks, index_a, min_visibility
    )

    point_b = get_point_2d(
        landmarks, index_b, min_visibility
    )

    return calculate_midpoint(point_a, point_b)


# ==================================================
# 3. TÍNH GÓC THẲNG HÀNG CƠ THỂ
# ==================================================

def get_body_alignment(
    landmarks,
    min_visibility=0.5
):
    """
    Tính góc vai - hông - mắt cá chân.

    Hỗ trợ đánh giá tư thế Push-up và Plank.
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

    if (
        shoulder is None
        or hip is None
        or ankle is None
    ):
        return None

    return calculate_angle(
        shoulder,
        hip,
        ankle
    )


# ==================================================
# 4. CHUẨN HÓA KẾT QUẢ BÀI TẬP
# ==================================================

def make_result(
    exercise,
    reps,
    state,
    feedback,
    valid=True,
    **extra
):
    """
    Chuẩn hóa kết quả trả về cho giao diện.

    Các thông tin cơ bản:
    - exercise: Tên bài tập.
    - reps: Số lần thực hiện.
    - state: Trạng thái hiện tại.
    - feedback: Phản hồi.
    - valid: Dữ liệu landmarks có hợp lệ không.

    Có thể bổ sung thông tin như angle, duration...
    """

    result = {
        "exercise": exercise,
        "reps": reps,
        "state": state,
        "feedback": feedback,
        "valid": valid
    }

    result.update(extra)

    return result
