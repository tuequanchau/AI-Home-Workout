# File: tests/conftest.py
"""Cac ham tro giup dung chung cho bo kiem thu pytest."""
import math
import pytest


def make_landmarks(overrides=None, default_visibility=0.9):
    """Tao danh sach 33 landmark dang dict (x, y, z, visibility)."""
    points = [
        {"x": 0.0, "y": 0.0, "z": 0.0, "visibility": default_visibility}
        for _ in range(33)
    ]
    if overrides:
        for idx, value in overrides.items():
            if isinstance(value, dict):
                points[idx] = {
                    "x": float(value.get("x", 0.0)),
                    "y": float(value.get("y", 0.0)),
                    "z": float(value.get("z", 0.0)),
                    "visibility": float(value.get("visibility", default_visibility)),
                }
            else:
                x, y = value[0], value[1]
                z = value[2] if len(value) > 2 else 0.0
                vis = value[3] if len(value) > 3 else default_visibility
                points[idx] = {
                    "x": float(x),
                    "y": float(y),
                    "z": float(z),
                    "visibility": float(vis),
                }
    return points


def angle_points(angle_deg, vertex=(100.0, 100.0), length=100.0):
    """Tra ve 3 toa do (a, b, c) sao cho goc ABC bang dung angle_deg do."""
    vx, vy = vertex
    rad = math.radians(angle_deg)
    a = (vx + length, vy)
    b = (vx, vy)
    c = (vx + length * math.cos(rad), vy + length * math.sin(rad))
    return a, b, c


@pytest.fixture
def landmark_factory():
    """Fixture cung cap ham make_landmarks."""
    return make_landmarks


@pytest.fixture
def angle_factory():
    """Fixture cung cap ham angle_points."""
    return angle_points
