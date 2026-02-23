from .base import BaseServiceHandler
from services.forms import PreSurgeryForm

class PreSurgeryServiceHandler(BaseServiceHandler):
    form_class = PreSurgeryForm
    template_name = 'services/pre_surgery.html'