"""CourseController — API actions for Course records."""

from app.controllers.base_controller import BaseController
from app.models.course import Course


class CourseController(BaseController):
    model = Course
