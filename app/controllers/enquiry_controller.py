"""EnquiryController — API actions for Enquiry records."""

from app.controllers.base_controller import BaseController
from app.models.enquiry import Enquiry


class EnquiryController(BaseController):
    model = Enquiry
