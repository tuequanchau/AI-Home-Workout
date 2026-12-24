# File: tests/test_landmark.py
"""Kiem thu cac ham xu ly toa do landmark trong analysis/landmark_utils.py."""
from types import SimpleNamespace
import pytest

from analysis.landmark_utils import (
    LANDMARKS,
    get_landmark,
    get_point_2d,
    get_point_3d,
    is_landmark_valid,
)


def test_landmarks_constants_complete():
    """Kiem tra bang chi so MediaPipe Pose co du 12 khop chinh."""
    assert LANDMARKS["LEFT_SHOULDER"] == 11
    assert LANDMARKS["RIGHT_SHOULDER"] == 12
    assert LANDMARKS["LEFT_HIP"] == 23
    assert LANDMARKS["LEFT_KNEE"] == 25
    assert LANDMARKS["LEFT_ANKLE"] == 27


def test_get_landmark_from_list_of_dicts():
    """Doc landmark tu danh sach dict chuan cua PoseDetector."""
    data = [{"x": 10, "y": 20, "z": -1, "visibility": 0.85}]
    assert get_landmark(data, 0) == (10.0, 20.0, -1.0, 0.85)


def test_get_landmark_from_dict_int_and_str_keys():
    """Doc landmark tu dict co khoa dang int hoac str."""
    data = {11: (1, 2, 3, 0.9), "12": [4, 5]}
    assert get_landmark(data, 11) == (1.0, 2.0, 3.0, 0.9)
    assert get_landmark(data, 12) == (4.0, 5.0, 0.0, 1.0)


def test_get_landmark_from_object():
    """Doc landmark tu doi tuong co thuoc tinh x, y, z, visibility."""
    obj = SimpleNamespace(x=0.5, y=0.6, z=-0.2, visibility=0.75)
    assert get_landmark([obj], 0) == (0.5, 0.6, -0.2, 0.75)


def test_get_landmark_invalid_inputs_return_none():
    """Tra ve None khi thieu du lieu, vuot chi so hoac gia tri NaN/inf."""
    assert get_landmark([], 0) is None
    assert get_landmark(None, 0) is None
    assert get_landmark([{"x": None, "y": 10}], 0) is None
    assert get_landmark([(1,)], 0) is None
    assert get_landmark([{"x": float("nan"), "y": 1.0}], 0) is None
    assert get_landmark([{"x": float("inf"), "y": 1.0}], 0) is None


def test_visibility_and_point_extractors():
    """Kiem tra nguong visibility voi is_landmark_valid, get_point_2d, get_point_3d."""
    data = [
        {"x": 12.5, "y": 34.5, "z": -0.5, "visibility": 0.8},
        {"x": 12.5, "y": 34.5, "z": -0.5, "visibility": 0.2},
    ]
    assert is_landmark_valid(data, 0, min_visibility=0.5) is True
    assert is_landmark_valid(data, 1, min_visibility=0.5) is False
    assert is_landmark_valid(data, 99, min_visibility=0.5) is False

    assert get_point_2d(data, 0) == (12.5, 34.5)
    assert get_point_2d(data, 1) is None

    assert get_point_3d(data, 0) == (12.5, 34.5, -0.5)
    assert get_point_3d(data, 1) is None
