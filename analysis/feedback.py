
"""
feedback.py

Quản lý phản hồi cho các bài tập trong AI Fitness Application.

Các bài tập được hỗ trợ:
1. Squat
2. Jumping Jack
3. High Knees
4. Push-up
5. Plank
6. Standing Side Leg Raises
7. Single-Leg Romanian Deadlift
8. Skater Squat
9. Leg Raise
10. Reverse Lunge
"""


class FeedbackManager:
    """
    Quản lý thông báo và phản hồi cho người tập.
    """

    def __init__(self):

        # Phản hồi khi không nhận diện được cơ thể
        self.invalid_feedback = (
            "Không nhận diện rõ tư thế. "
            "Hãy điều chỉnh vị trí trước camera."
        )

        # Phản hồi mặc định theo trạng thái từng bài tập
        self.feedback_messages = {

            # =====================================
            # 1. SQUAT
            # =====================================
            "squat": {
                "STANDING": "Giữ tư thế đứng thẳng, chuẩn bị Squat.",
                "DESCENDING": "Đang hạ người. Hãy giữ lưng ổn định.",
                "BOTTOM": "Bạn đã hạ người. Hãy đứng lên để hoàn thành lần tập.",
                "ASCENDING": "Tiếp tục đứng lên.",
                "DEFAULT": "Tiếp tục thực hiện động tác Squat."
            },

            # =====================================
            # 2. JUMPING JACK
            # =====================================
            "jumping_jack": {
                "CLOSED": "Hai chân khép lại, chuẩn bị bật mở.",
                "OPEN": "Đang mở rộng tay và chân.",
                "OPENING": "Tiếp tục mở rộng tay và chân.",
                "CLOSING": "Khép tay và chân để hoàn thành chu kỳ.",
                "DEFAULT": "Tiếp tục thực hiện Jumping Jack."
            },

            # =====================================
            # 3. HIGH KNEES
            # =====================================
            "high_knees": {
                "READY": "Bắt đầu nâng cao gối luân phiên.",
                "KNEE_UP": "Tiếp tục nâng gối và đổi chân.",
                "DEFAULT": "Hãy duy trì nhịp nâng gối ổn định."
            },

            # =====================================
            # 4. PUSH-UP
            # =====================================
            "push_up": {
                "TOP": "Giữ cơ thể ổn định ở tư thế chống đẩy.",
                "BOTTOM": "Tiếp tục đẩy người lên.",
                "LOWERING": "Từ từ hạ thấp cơ thể.",
                "PUSHING_UP": "Đẩy người trở về vị trí ban đầu.",
                "DEFAULT": "Tiếp tục thực hiện Push-up."
            },

            # =====================================
            # 5. PLANK
            # =====================================
            "plank": {
                "NOT_STARTED": "Chuẩn bị vào tư thế Plank.",
                "HOLDING": "Đang giữ tư thế. Hãy duy trì sự ổn định.",
                "ADJUST_POSITION": "Hãy điều chỉnh để thân người thẳng hơn.",
                "DEFAULT": "Duy trì tư thế Plank ổn định."
            },

            # =====================================
            # 6. STANDING SIDE LEG RAISES
            # =====================================
            "standing_side_leg_raises": {
                "CLOSED": "Chuẩn bị nâng chân sang ngang.",
                "OPEN": "Đang nâng chân. Hãy giữ thân người ổn định.",
                "DEFAULT": "Tiếp tục nâng và hạ chân có kiểm soát."
            },

            # =====================================
            # 7. SINGLE-LEG ROMANIAN DEADLIFT
            # =====================================
            "single_leg_romanian_deadlift": {
                "STANDING": "Giữ thăng bằng ở tư thế đứng.",
                "HINGING": "Nghiêng thân người có kiểm soát và giữ thăng bằng.",
                "DEFAULT": "Giữ cơ thể ổn định khi thực hiện động tác."
            },

            # =====================================
            # 8. SKATER SQUAT
            # =====================================
            "skater_squat": {
                "STANDING": "Chuẩn bị hạ người.",
                "LOWERED": "Đang hạ người. Hãy giữ thăng bằng.",
                "DEFAULT": "Tiếp tục thực hiện Skater Squat."
            },

            # =====================================
            # 9. LEG RAISE
            # =====================================
            "leg_raise": {
                "LOWERED": "Tiếp tục nâng chân.",
                "RAISED": "Đã nâng chân. Hãy hạ chân có kiểm soát.",
                "DEFAULT": "Thực hiện động tác nâng và hạ chân từ từ."
            },

            # =====================================
            # 10. REVERSE LUNGE
            # =====================================
            "reverse_lunge": {
                "STANDING": "Chuẩn bị bước chân về phía sau.",
                "LOWERED": "Đang hạ người. Hãy giữ thân người ổn định.",
                "DEFAULT": "Trở về tư thế đứng để hoàn thành chu kỳ."
            }
        }

    # =================================================
    # CHUẨN HÓA TÊN BÀI TẬP
    # =================================================

    def normalize_exercise_name(self, exercise):
        """
        Chuẩn hóa tên bài tập để tránh sai khác
        do chữ hoa, chữ thường hoặc khoảng trắng.
        """

        if not isinstance(exercise, str):
            return ""

        return exercise.strip().lower().replace(" ", "_").replace("-", "_")

    # =================================================
    # LẤY PHẢN HỒI THEO TRẠNG THÁI
    # =================================================

    def get_feedback(
        self,
        exercise,
        state,
        valid=True,
        **metrics
    ):
        """
        Lấy phản hồi tương ứng với bài tập và trạng thái.

        Parameters
        ----------
        exercise : str
            Tên bài tập.

        state : str
            Trạng thái hiện tại của bài tập.

        valid : bool
            Dữ liệu landmarks có hợp lệ hay không.

        metrics : dict
            Các thông số bổ sung như góc khớp,
            độ thẳng cơ thể hoặc vị trí tay chân.
        """

        if not valid:
            return self.invalid_feedback

        exercise_name = self.normalize_exercise_name(
            exercise
        )

        if not isinstance(state, str):
            state = ""

        state = state.strip().upper()

        exercise_feedback = self.feedback_messages.get(
            exercise_name
        )

        if exercise_feedback is None:
            return "Hãy tiếp tục thực hiện bài tập."

        # Lấy phản hồi theo trạng thái
        message = exercise_feedback.get(
            state,
            exercise_feedback["DEFAULT"]
        )

        # Có thể bổ sung phản hồi dựa trên thông số
        return self._check_metrics(
            exercise_name,
            message,
            metrics
        )

    # =================================================
    # KIỂM TRA THÔNG SỐ VÀ BỔ SUNG PHẢN HỒI
    # =================================================

    def _check_metrics(
        self,
        exercise,
        default_message,
        metrics
    ):
        """
        Bổ sung phản hồi khi có thông số cần chú ý.

        Các ngưỡng ở đây là giá trị khởi đầu,
        cần kiểm thử và hiệu chỉnh thực tế.
        """

        # Phản hồi cho Push-up
        if exercise == "push_up":

            alignment = metrics.get("alignment")

            if alignment is not None and alignment < 145:
                return (
                    "Hãy điều chỉnh tư thế để giữ thân người "
                    "thẳng và ổn định hơn."
                )

        # Phản hồi cho Plank
        elif exercise == "plank":

            alignment = metrics.get("angle")

            if alignment is not None and alignment < 155:
                return (
                    "Hãy điều chỉnh tư thế để vai, hông "
                    "và mắt cá chân thẳng hàng hơn."
                )

        # Phản hồi cho Squat
        elif exercise == "squat":

            angle = metrics.get("angle")

            if angle is not None and angle > 120:
                return (
                    "Bạn có thể cần hạ người sâu hơn "
                    "nếu vẫn giữ được tư thế ổn định."
                )

        # Phản hồi cho Jumping Jack
        elif exercise == "jumping_jack":

            arms_open = metrics.get("arms_open")
            legs_open = metrics.get("legs_open")

            if arms_open is False:
                return "Hãy mở rộng tay cao hơn."

            if legs_open is False:
                return "Hãy mở rộng hai chân hơn."

        return default_message


# =====================================================
# TẠO ĐỐI TƯỢNG DÙNG CHUNG
# =====================================================

feedback_manager = FeedbackManager()


def get_feedback(exercise, state, valid=True, **metrics):
    """
    Hàm gọi nhanh để các file bài tập sử dụng.
    """

    return feedback_manager.get_feedback(
        exercise,
        state,
        valid,
        **metrics
    )
