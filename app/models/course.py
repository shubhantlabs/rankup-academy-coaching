"""Course model — one row of the courses table."""

from app.models.base import BaseModel


class Course(BaseModel):
    table = "courses"
    fields = ['name', 'fee', 'duration', 'description']
