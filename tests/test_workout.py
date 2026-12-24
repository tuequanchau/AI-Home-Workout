# File: tests/test_workout.py
"""Kiem thu dieu phoi buoi tap trong core/workout_manager.py."""
from unittest.mock import patch
import pytest

from core.workout_manager import EXERCISES, WorkoutManager, normalize_exercise
from tests.conftest import angle_points, make_landmarks


def test_normalize_exercise_aliases_and_invalid():
    """Chuan hoa ten bai tap (viet hoa, dau gach ngang, alias) va ten sai."""
    assert normalize_exercise("Squat") == "squat"
    assert normalize_exercise("Jumping-Jack") == "jumping_jack"
    assert normalize_exercise("pushups") == "push_up"
    assert normalize_exercise("standing_side_leg_raises") == "stand_side_leg_raises"
    assert normalize_exercise("single_leg_rdl") == "single_leg_romanian_deadlift"
    assert normalize_exercise("invalid_exercise") is None


def test_health_loads_all_10_real_analysis_engines():
    """Ca 10 bai tap deu phai nap duoc engine 'analysis' that, khong bi fallback."""
    manager = WorkoutManager()
    health = manager.get_health()
    assert health["import_errors"] == {}
    assert set(health["engines"].keys()) == set(EXERCISES.keys())
    assert all(engine == "analysis" for engine in health["engines"].values())


def test_session_lifecycle_start_pause_resume_stop():
    """Kiem tra vong doi buoi tap: start -> feed -> pause -> resume -> stop."""
    manager = WorkoutManager()

    with patch.object(manager, "ensure_camera"):
        s = manager.start_session("squat")
        assert s["session_active"] is True
        assert s["running"] is True
        assert s["exercise"] == "squat"
        assert s["reps"] == 0

        # Dua chuoi khung hinh 1 rep Squat
        for deg in (170, 115, 90, 120, 165):
            a, b, c = angle_points(deg)
            lm = make_landmarks({
                23: a, 25: b, 27: c,
                24: a, 26: b, 28: c,
            })
            manager._feed(lm)

        assert manager.get_status()["reps"] == 1

        # Tam dung -> feed them 1 chu ky khong duoc tang rep
        p = manager.pause_session()
        assert p["paused"] is True and p["running"] is False
        for deg in (170, 115, 90, 120, 165):
            a, b, c = angle_points(deg)
            manager._feed(make_landmarks({23: a, 25: b, 27: c, 24: a, 26: b, 28: c}))
        assert manager.get_status()["reps"] == 1

        # Tiep tuc & ket thuc -> luu tong ket
        r = manager.resume_session()
        assert r["paused"] is False and r["running"] is True

        summary = manager.stop_session()
        assert summary is not None
        assert summary["exercise"] == "squat"
        assert summary["reps"] == 1
        assert manager.get_status()["session_active"] is False


def test_set_exercise_invalid_raises():
    """Chon ten bai tap khong hop le phai bao loi ValueError."""
    manager = WorkoutManager()
    with pytest.raises(ValueError):
        manager.set_exercise("not_a_real_exercise")
