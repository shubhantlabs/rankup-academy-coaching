"""Enquiry model — one row of the enquiries table."""

from app.models.base import BaseModel


class Enquiry(BaseModel):
    table = "enquiries"
    fields = ['name', 'phone', 'course', 'status']
