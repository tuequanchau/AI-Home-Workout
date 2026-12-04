"""
feedback.py

Quản lý nội dung phản hồi (feedback) hiển thị trên giao diện tập luyện AI Fitness.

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
    Quản lý thông báo và phản hồi hướng dẫn tư thế cho người tập.
    """

    def __init__(self):
        # Phản hồi khi camera chưa bắt được đủ khớp cơ thể
        self.invalid_feedback = (
            "Chưa nhận diện rõ cơ thể. Hãy lùi lại và đứng trọn trong khung hình."
        )

        # Phản hồi chuẩn theo từng trạng thái của 10 bài tập
        self.feedback_messages = {
            # =====================================
            # 1. SQUAT
            # =====================================
            "squat": {
                "STANDING": "Tư thế chuẩn bị tốt! Giữ thẳng lưng và bắt đầu hạ hông xuống.",
                "DESCENDING": "Đang hạ người, hãy đẩy hông ra sau và giữ thẳng lưng.",
                "BOTTOM": "Độ sâu chuẩn rồi! Đạp mạnh gót chân để đứng thẳng dậy.",
                "ASCENDING": "Tiếp tục nâng người lên và duỗi thẳng đầu gối.",
                "DEFAULT": "Giữ thẳng lưng và duy trì nhịp độ Squat đều đặn."
            },

            # =====================================
            # 2. JUMPING JACK
            # =====================================
            "jumping_jack": {
                "CLOSED": "Đứng thẳng khép chân, sẵn sàng bật nhảy mở rộng tay và chân.",
                "OPEN": "Bật nhảy rất tốt! Thu tay và khép hai chân về vị trí ban đầu.",
                "OPENING": "Vung hai tay cao qua đầu và bật chân rộng hơn vai.",
                "CLOSING": "Hạ hai tay sát thân người và khép gọn hai chân.",
                "DEFAULT": "Giữ nhịp bật nhảy đều và tiếp đất nhẹ nhàng bằng mũi chân."
            },

            # =====================================
            # 3. HIGH KNEES
            # =====================================
            "high_knees": {
                "READY": "Đứng thẳng người, chuẩn bị nâng cao đầu gối luân phiên hai chân.",
                "KNEE_UP": "Nhịp độ tốt lắm! Nâng gối cao ngang hông và đổi chân liên tục.",
                "DEFAULT": "Giữ lưng thẳng, đánh tay đều và nâng gối cao ngang hông."
            },

            # =====================================
            # 4. PUSH-UP
            # =====================================
            "push_up": {
                "TOP": "Tư thế chống đẩy chuẩn. Siết cơ bụng và từ từ hạ ngực xuống.",
                "BOTTOM": "Xuống đủ sâu rồi! Đẩy mạnh hai tay để nâng người trở lại.",
                "LOWERING": "Hạ thấp ngực có kiểm soát, giữ khuỷu tay khép nhẹ.",
                "PUSHING_UP": "Đẩy thẳng tay lên và giữ lưng, hông thẳng hàng.",
                "DEFAULT": "Giữ thân người thành một đường thẳng từ vai đến gót chân."
            },

            # =====================================
            # 5. PLANK
            # =====================================
            "plank": {
                "NOT_STARTED": "Chống khuỷu tay vuông góc vai, duỗi thẳng chân để bắt đầu Plank.",
                "HOLDING": "Tư thế rất chuẩn! Giữ lưng thẳng, siết chặt cơ bụng và hít thở đều.",
                "ADJUST_POSITION": "Điều chỉnh lại hông để vai, hông và gót chân tạo thành đường thẳng.",
                "DEFAULT": "Siết chặt cơ bụng và giữ thân người ổn định."
            },

            # =====================================
            # 6. STANDING SIDE LEG RAISES
            # =====================================
            "standing_side_leg_raises": {
                "CLOSED": "Đứng thẳng giữ hông cố định, chuẩn bị đá một chân sang ngang.",
                "OPEN": "Nâng chân tốt! Giữ thân trên thẳng và từ từ hạ chân về vị trí cũ.",
                "DEFAULT": "Giữ vững chân trụ, nâng và hạ chân sang ngang có kiểm soát."
            },

            # =====================================
            # 7. SINGLE-LEG ROMANIAN DEADLIFT
            # =====================================
            "single_leg_romanian_deadlift": {
                "STANDING": "Đứng thẳng giữ thăng bằng trên một chân, chuẩn bị gập hông.",
                "HINGING": "Độ gập hông rất tốt! Siết cơ đùi sau và nâng thân người thẳng dậy.",
                "DEFAULT": "Giữ lưng phẳng, hơi chùng nhẹ gối trụ để giữ thăng bằng."
            },

            # =====================================
            # 8. SKATER SQUAT
            # =====================================
            "skater_squat": {
                "STANDING": "Giữ thăng bằng trên một chân, chuẩn bị khuỵu gối hạ người.",
                "LOWERED": "Giữ thăng bằng tốt! Đạp mạnh chân trụ để đứng thẳng trở lại.",
                "DEFAULT": "Hạ người có kiểm soát, giữ đầu gối hướng thẳng theo mũi chân."
            },

            # =====================================
            # 9. LEG RAISE
            # =====================================
            "leg_raise": {
                "LOWERED": "Nằm thẳng lưng, siết cơ bụng và từ từ nâng hai chân lên.",
                "RAISED": "Độ cao chuẩn rồi! Hạ chân xuống chậm rãi, không để gót chạm sàn.",
                "DEFAULT": "Ép sát lưng dưới xuống sàn và nâng hạ chân có kiểm soát."
            },

            # =====================================
            # 10. REVERSE LUNGE
            # =====================================
            "reverse_lunge": {
                "STANDING": "Đứng thẳng ổn định, bước một chân ra sau và hạ thấp đầu gối.",
                "LOWERED": "Tư thế chùng chân chuẩn! Đạp gót chân trước để đứng thẳng dậy.",
                "DEFAULT": "Giữ thân trên thẳng đứng, không để gối trước vượt quá mũi chân."
            }
        }

        # Câu giải thích VÌ SAO một lần tập chưa được tính (kèm số đo thực tế).
        # Cách thêm cho bài khác: thêm mục {"TÊN_LỖI": "câu có {số_đo}"} rồi gọi
        # get_issue_feedback("tên_bài", "TÊN_LỖI", số_đo=...) trong file bài tập.
        self.issue_messages = {
            "squat": {
                "NOT_DEEP": (
                    "Chưa tính lần này: gối chỉ gập tới {min_angle:.0f}°, "
                    "cần xuống dưới {target:.0f}°. Hãy hạ người sâu hơn."
                ),
            },
        }

    # =================================================
    # CHUẨN HÓA TÊN BÀI TẬP
    # =================================================
    def normalize_exercise_name(self, exercise):
        """
        Chuẩn hóa tên bài tập để tránh sai khác do chữ hoa, chữ thường hoặc khoảng trắng.
        """
        if not isinstance(exercise, str):
            return ""
        return exercise.strip().lower().replace(" ", "_").replace("-", "_")

    # =================================================
    # LẤY PHẢN HỒI THEO TRẠNG THÁI
    # =================================================
    def get_feedback(self, exercise, state, valid=True, **metrics):
        """
        Lấy phản hồi tương ứng với bài tập, trạng thái và các thông số góc độ.
        """
        if not valid:
            return self.invalid_feedback

        exercise_name = self.normalize_exercise_name(exercise)

        if not isinstance(state, str):
            state = ""
        state = state.strip().upper()

        exercise_feedback = self.feedback_messages.get(exercise_name)
        if exercise_feedback is None:
            return "Tiếp tục duy trì động tác đúng kỹ thuật nhé."

        message = exercise_feedback.get(state, exercise_feedback["DEFAULT"])

        return self._check_metrics(
            exercise_name,
            state,
            message,
            metrics
        )

    # =================================================
    # GIẢI THÍCH VÌ SAO LẦN TẬP CHƯA ĐƯỢC TÍNH
    # =================================================
    def get_issue_feedback(self, exercise, issue, **metrics):
        """
        Trả về câu giải thích lỗi (có số đo) hoặc None nếu chưa có câu cho lỗi này.
        Khác get_feedback: đây là cảnh báo nhất thời khi một lần tập bị bỏ qua,
        không phải hướng dẫn bước tiếp theo.
        """
        name = self.normalize_exercise_name(exercise)
        template = self.issue_messages.get(name, {}).get(str(issue).strip().upper())

        if template is None:
            return None

        try:
            return template.format(**metrics)
        except (KeyError, IndexError, ValueError, TypeError):
            return template

    # =================================================
    # KIỂM TRA THÔNG SỐ VÀ TINH CHỈNH PHẢN HỒI
    # =================================================
    def _check_metrics(self, exercise, state, default_message, metrics):
        """
        Tinh chỉnh lời nhắc chi tiết dựa trên góc khớp và độ thẳng cơ thể thực tế.
        """
        # 1. Squat: Chỉ nhắc hạ sâu hơn khi đang ở giai đoạn hạ người (DESCENDING)
        if exercise == "squat":
            if state == "DESCENDING":
                if "remaining" in metrics:
                    # squat.py truyền "remaining" = số độ còn thiếu để đạt độ sâu tính lần tập
                    # (None khi người tập đang đứng lên lại -> không nhắc hạ người)
                    remaining = metrics.get("remaining")
                    if remaining is not None and remaining > 0:
                        return (
                            f"Hạ thêm khoảng {remaining:.0f}° nữa: "
                            "đẩy hông ra sau như đang ngồi ghế."
                        )
                else:
                    # Cách cũ: chỉ có góc gối hiện tại
                    angle = metrics.get("angle")
                    if angle is not None and angle > 105:
                        return "Hạ thấp hông thêm chút nữa, đẩy mông ra sau như đang ngồi ghế."

        # 2. Jumping Jack: Nhắc mở rộng tay/chân nếu chưa đạt biên độ
        elif exercise == "jumping_jack":
            arms_open = metrics.get("arms_open")
            legs_open = metrics.get("legs_open")
            if arms_open is False:
                return "Vung hai tay cao qua đầu hơn nữa nhé."
            if legs_open is False:
                return "Bật nhảy mở rộng hai chân hơn chiều rộng vai."

        # 3. Push-up: Cảnh báo ngay nếu lưng bị võng hoặc mông nhô cao
        elif exercise == "push_up":
            alignment = metrics.get("alignment")
            if alignment is not None and alignment < 145:
                return "Giữ lưng và hông thẳng hàng với chân, tránh võng lưng hoặc nhô mông."

        # 4. Plank: Cảnh báo khi thân người mất đường thẳng
        elif exercise == "plank":
            angle = metrics.get("angle")
            if angle is not None and angle < 155:
                return "Điều chỉnh lại hông để vai, hông và gót chân thẳng hàng hơn."

        # 5. Leg Raise: Nhắc nâng cao hơn khi đang ở nửa dưới biên độ
        elif exercise == "leg_raise":
            angle = metrics.get("angle")
            if state == "LOWERED" and angle is not None and 110 < angle < 145:
                return "Tiếp tục nâng chân cao thêm chút nữa, giữ thẳng đầu gối."

        # 6. Reverse Lunge: Nhắc hạ sâu gối khi đang xuống tấn
        elif exercise == "reverse_lunge":
            angle = metrics.get("angle")
            if state == "STANDING" and angle is not None and 110 < angle < 145:
                return "Hạ thấp đầu gối sau gần chạm sàn hơn, giữ thẳng lưng."

        # 7. Skater Squat: Nhắc hạ sâu hơn khi đang khuỵu gối
        elif exercise == "skater_squat":
            angle = metrics.get("angle")
            if state == "STANDING" and angle is not None and 105 < angle < 145:
                return "Hạ hông sâu hơn một chút và giữ thăng bằng trên chân trụ."

        # 8. Single-Leg Romanian Deadlift: Nhắc gập hông sâu hơn khi đang cúi người
        elif exercise == "single_leg_romanian_deadlift":
            angle = metrics.get("angle")
            if state == "STANDING" and angle is not None and 135 < angle < 155:
                return "Gập hông sâu hơn chút nữa, giữ lưng phẳng và chân trụ vững."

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


def get_issue_feedback(exercise, issue, **metrics):
    """
    Hàm gọi nhanh: câu giải thích vì sao lần tập chưa được tính.
    Trả về None nếu chưa có câu cho lỗi đó.
    """
    return feedback_manager.get_issue_feedback(exercise, issue, **metrics)
