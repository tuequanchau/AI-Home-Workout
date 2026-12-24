# File: tests/test_exercises.py
"""Kiem thu tron bo ca 10 bai tap trong package analysis/."""
from unittest.mock import patch

from analysis.high_knees import HighKneesCounter
from analysis.jumping_jack import JumpingJackCounter
from analysis.leg_raise import LegRaiseCounter
from analysis.plank import PlankCounter
from analysis.push_up import PushUpCounter
from analysis.reverse_lunge import ReverseLungeCounter
from analysis.single_leg_romanian_deadlift import SingleLegRomanianDeadliftCounter
from analysis.skater_squat import SkaterSquatCounter
from analysis.squat import SquatCounter
from analysis.standing_side_leg_raises import StandingSideLegRaisesCounter
from tests.conftest import angle_points, make_landmarks


# ======================== HAM TRO GIUP TAO KHUNG HINH ========================
def _body_alignment_overrides(align_deg, vis=0.9):
    """Tao 6 diem vai(11,12), hong(23,24), co chan(27,28) tao goc thang hang align_deg."""
    a, b, c = angle_points(align_deg)
    return {
        11: (*a, 0.0, vis), 12: (*a, 0.0, vis),
        23: (*b, 0.0, vis), 24: (*b, 0.0, vis),
        27: (*c, 0.0, vis), 28: (*c, 0.0, vis),
    }


def _knee_angle_frame(left_deg, right_deg=None, left_vis=0.9, right_vis=0.9):
    """Tao khung hinh gia lap goc dau goi trai va phai."""
    if right_deg is None:
        right_deg = left_deg
    la, lb, lc = angle_points(left_deg)
    ra, rb, rc = angle_points(right_deg)
    return make_landmarks({
        23: (*la, 0.0, left_vis), 25: (*lb, 0.0, left_vis), 27: (*lc, 0.0, left_vis),
        24: (*ra, 0.0, right_vis), 26: (*rb, 0.0, right_vis), 28: (*rc, 0.0, right_vis),
    })


def _jj_frame(arms_up, leg_ratio, vis=0.9):
    """Tao khung hinh Jumping Jack (arms_up=True -> co tay cao hon vai)."""
    wrist_y = 50.0 if arms_up else 200.0
    half_ankle = 50.0 * leg_ratio
    return make_landmarks({
        11: (100.0, 100.0, 0.0, vis), 12: (200.0, 100.0, 0.0, vis),
        15: (100.0, wrist_y, 0.0, vis), 16: (200.0, wrist_y, 0.0, vis),
        23: (100.0, 250.0, 0.0, vis), 24: (200.0, 250.0, 0.0, vis),
        27: (150.0 - half_ankle, 400.0, 0.0, vis),
        28: (150.0 + half_ankle, 400.0, 0.0, vis),
    })


# ---------------- 1. SQUAT ----------------
def test_squat_full_valid_rep():
    """Chu ky Squat dung (170 -> 115 -> 90 -> 120 -> 165) dem duoc 1 rep."""
    counter = SquatCounter()
    assert counter.update(_knee_angle_frame(170))["state"] == "STANDING"
    assert counter.update(_knee_angle_frame(115))["state"] == "DESCENDING"
    assert counter.update(_knee_angle_frame(90))["state"] == "BOTTOM"
    assert counter.update(_knee_angle_frame(120))["state"] == "ASCENDING"
    res = counter.update(_knee_angle_frame(165))
    assert res["state"] == "STANDING" and res["reps"] == 1


def test_squat_shallow_not_counted():
    """Ha nguoi chua du sau (chi xuong 115 do roi dung len) -> KHONG tinh rep."""
    counter = SquatCounter()
    counter.update(_knee_angle_frame(170))
    assert counter.update(_knee_angle_frame(115))["state"] == "DESCENDING"
    res = counter.update(_knee_angle_frame(165))
    assert res["state"] == "STANDING" and res["reps"] == 0


def test_squat_visibility_and_reset():
    """Khuat 1 chan van hop le; khuat 2 chan -> valid=False; reset dua ve 0."""
    counter = SquatCounter()
    one_leg = counter.update(_knee_angle_frame(95, 95, left_vis=0.9, right_vis=0.1))
    assert one_leg["valid"] is True and one_leg["right_angle"] is None

    no_legs = counter.update(_knee_angle_frame(90, 90, left_vis=0.1, right_vis=0.1))
    assert no_legs["valid"] is False and no_legs["angle"] is None

    counter.reset()
    assert counter.reps == 0 and counter.state == "STANDING"


# ---------------- 2. JUMPING JACK ----------------
def test_jumping_jack_full_rep_with_stable_frames():
    """Can du 2 khung hinh lien tiep OPEN roi 2 khung CLOSED de tinh 1 rep."""
    counter = JumpingJackCounter(stable_frames=2)
    assert counter.update(_jj_frame(True, 1.8))["state"] == "CLOSED"
    assert counter.update(_jj_frame(True, 1.8))["state"] == "OPEN"
    r1 = counter.update(_jj_frame(False, 0.9))
    assert r1["state"] == "OPEN" and r1["reps"] == 0
    r2 = counter.update(_jj_frame(False, 0.9))
    assert r2["state"] == "CLOSED" and r2["reps"] == 1


def test_jumping_jack_invalid_and_reset():
    """Gio tay khong dang chan khong mo; khuat khop reset counter; reset dua ve 0."""
    counter = JumpingJackCounter(stable_frames=2)
    counter.update(_jj_frame(True, 1.0))
    assert counter.update(_jj_frame(True, 1.0))["state"] == "CLOSED"

    counter.update(_jj_frame(True, 1.8))
    res = counter.update(_jj_frame(True, 1.8, vis=0.1))
    assert res["valid"] is False and counter.open_frames == 0

    counter.reset()
    assert counter.reps == 0 and counter.state == "CLOSED"


# ---------------- 3. HIGH KNEES ----------------
def test_high_knees_counts_alternating_legs():
    counter = HighKneesCounter(lift_threshold=0.04)
    ready = make_landmarks({23: (100, 200), 24: (150, 200), 25: (100, 300), 26: (150, 300)})
    left_up = make_landmarks({23: (100, 200), 24: (150, 200), 25: (100, 150), 26: (150, 300)})
    right_up = make_landmarks({23: (100, 200), 24: (150, 200), 25: (100, 300), 26: (150, 150)})

    assert counter.update(ready)["reps"] == 0
    assert counter.update(left_up)["reps"] == 1
    assert counter.update(left_up)["reps"] == 1
    assert counter.update(right_up)["reps"] == 2
    assert counter.update(make_landmarks({}, default_visibility=0.1))["valid"] is False


# ---------------- 4. PUSH-UP ----------------
def test_push_up_full_rep_and_invalid():
    counter = PushUpCounter()

    def make_pushup(elbow_deg, align_deg=175, vis=0.9):
        sa, sb, sc = angle_points(align_deg, vertex=(0, 0))
        _, eb, ec = angle_points(elbow_deg, vertex=(sa[0] - 100.0, sa[1]), length=100.0)
        return make_landmarks({
            11: (*sa, 0.0, vis), 12: (*sa, 0.0, vis),
            13: (*eb, 0.0, vis), 14: (*eb, 0.0, vis),
            15: (*ec, 0.0, vis), 16: (*ec, 0.0, vis),
            23: (*sb, 0.0, vis), 24: (*sb, 0.0, vis),
            27: (*sc, 0.0, vis), 28: (*sc, 0.0, vis),
        }, default_visibility=vis)

    assert counter.update(make_pushup(165))["state"] == "TOP"
    assert counter.update(make_pushup(90))["state"] == "BOTTOM"
    res = counter.update(make_pushup(160))
    assert res["state"] == "TOP" and res["reps"] == 1
    assert counter.update(make_pushup(90, vis=0.1))["valid"] is False


# ---------------- 5. PLANK ----------------
def test_plank_accumulates_duration_and_pauses_on_bad_form():
    counter = PlankCounter(alignment_threshold=155)
    good = make_landmarks(_body_alignment_overrides(175))
    bad = make_landmarks(_body_alignment_overrides(130))
    obscured = make_landmarks(_body_alignment_overrides(175, vis=0.1), default_visibility=0.1)

    with patch("analysis.plank.time.monotonic", side_effect=[100.0, 105.0, 108.0, 110.0]):
        r1 = counter.update(good)
        assert r1["state"] == "HOLDING" and r1["duration"] == 0.0

        r2 = counter.update(good)
        assert r2["state"] == "HOLDING" and r2["duration"] == 5.0

        r3 = counter.update(bad)
        assert r3["state"] == "ADJUST_POSITION" and r3["duration"] == 8.0

        r4 = counter.update(obscured)
        assert r4["valid"] is False and r4["state"] == "NOT_STARTED"


# ---------------- 6. STANDING SIDE LEG RAISES ----------------
def test_standing_side_leg_raises_left_and_right():
    counter = StandingSideLegRaisesCounter(open_ratio=0.8, closed_ratio=0.35)
    closed = make_landmarks({23: (100, 200), 24: (200, 200), 27: (110, 400), 28: (190, 400)})
    left_open = make_landmarks({23: (100, 200), 24: (200, 200), 27: (10, 380), 28: (190, 400)})
    right_open = make_landmarks({23: (100, 200), 24: (200, 200), 27: (110, 400), 28: (290, 380)})

    assert counter.update(closed)["state"] == "CLOSED"
    assert counter.update(left_open)["state"] == "OPEN"
    assert counter.update(closed)["reps"] == 1
    assert counter.update(right_open)["state"] == "OPEN"
    assert counter.update(closed)["reps"] == 2
    assert counter.update(make_landmarks({}, default_visibility=0.1))["valid"] is False


# ---------------- 7. SINGLE-LEG ROMANIAN DEADLIFT ----------------
def test_single_leg_rdl_full_rep():
    counter = SingleLegRomanianDeadliftCounter()
    assert counter.update(make_landmarks(_body_alignment_overrides(175)))["state"] == "STANDING"
    assert counter.update(make_landmarks(_body_alignment_overrides(120)))["state"] == "HINGING"
    res = counter.update(make_landmarks(_body_alignment_overrides(170)))
    assert res["state"] == "STANDING" and res["reps"] == 1


# ---------------- 8. SKATER SQUAT ----------------
def test_skater_squat_full_rep():
    counter = SkaterSquatCounter()
    assert counter.update(_knee_angle_frame(170))["state"] == "STANDING"
    assert counter.update(_knee_angle_frame(95))["state"] == "LOWERED"
    res = counter.update(_knee_angle_frame(165))
    assert res["state"] == "STANDING" and res["reps"] == 1


# ---------------- 9. LEG RAISE ----------------
def test_leg_raise_full_rep():
    counter = LegRaiseCounter()

    def leg_frame(deg, vis=0.9):
        a, b, c = angle_points(deg)
        return make_landmarks({
            11: (*a, 0.0, vis), 23: (*b, 0.0, vis), 25: (*c, 0.0, vis),
            12: (*a, 0.0, vis), 24: (*b, 0.0, vis), 26: (*c, 0.0, vis),
        })

    assert counter.update(leg_frame(170))["state"] == "LOWERED"
    assert counter.update(leg_frame(95))["state"] == "RAISED"
    res = counter.update(leg_frame(165))
    assert res["state"] == "LOWERED" and res["reps"] == 1


# ---------------- 10. REVERSE LUNGE ----------------
def test_reverse_lunge_full_rep():
    counter = ReverseLungeCounter()
    assert counter.update(_knee_angle_frame(170))["state"] == "STANDING"
    assert counter.update(_knee_angle_frame(95))["state"] == "LOWERED"
    res = counter.update(_knee_angle_frame(165))
    assert res["state"] == "STANDING" and res["reps"] == 1
