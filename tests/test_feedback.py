# File: tests/test_feedback.py
"""Kiem thu he thong phan hoi tu the trong analysis/feedback.py."""
import pytest

from analysis.feedback import FeedbackManager, get_feedback, get_issue_feedback


ALL_EXERCISES = [
    ("squat", "STANDING"),
    ("jumping_jack", "CLOSED"),
    ("high_knees", "READY"),
    ("push_up", "TOP"),
    ("plank", "HOLDING"),
    ("standing_side_leg_raises", "CLOSED"),
    ("single_leg_romanian_deadlift", "STANDING"),
    ("skater_squat", "STANDING"),
    ("leg_raise", "LOWERED"),
    ("reverse_lunge", "STANDING"),
]


@pytest.mark.parametrize("exercise,state", ALL_EXERCISES)
def test_get_feedback_valid_for_all_10_exercises(exercise, state):
    """Ca 10 bai tap deu tra ve chuoi phan hoi tieng Viet hop le."""
    msg = get_feedback(exercise, state, valid=True)
    assert isinstance(msg, str) and len(msg.strip()) > 0


def test_get_feedback_invalid_returns_warning():
    """Khi valid=False phai tra ve thong bao chua nhan dien ro co the."""
    mgr = FeedbackManager()
    msg = get_feedback("squat", "STANDING", valid=False)
    assert msg == mgr.invalid_feedback


def test_get_feedback_dynamic_metrics():
    """Phan hoi dong theo goc khop (Squat chua du sau, Push-up/Plank lech lung)."""
    squat_tip = get_feedback("squat", "DESCENDING", valid=True, angle=115)
    assert "hạ thấp" in squat_tip.lower() or "sâu" in squat_tip.lower()

    pushup_tip = get_feedback("push_up", "BOTTOM", valid=True, alignment=130)
    assert "thẳng" in pushup_tip.lower() or "võng" in pushup_tip.lower()

    plank_tip = get_feedback("plank", "ADJUST_POSITION", valid=True, angle=140)
    assert "hông" in plank_tip.lower() or "thẳng" in plank_tip.lower()


def test_get_feedback_unknown_exercise_fallback():
    """Bai tap khong ton tai van tra ve phan hoi mac dinh an toan."""
    msg = get_feedback("unknown_exercise", "ANY_STATE", valid=True)
    assert isinstance(msg, str) and len(msg) > 0


def test_get_issue_feedback():
    """Kiem tra phan hoi loi cu the va truong hop loi khong ton tai."""
    assert get_issue_feedback("squat", "not_deep") is not None
    assert get_issue_feedback("squat", "nonexistent_issue") is None
