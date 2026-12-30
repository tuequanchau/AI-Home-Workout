"""Compatibility entry point used by the README command.

Keep one FastAPI application instance so the documented interface.main:app
command exposes the same camera, workout, summary, and competition routes.
"""
from main import app

__all__ = ["app"]
