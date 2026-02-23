from django import forms
from services.models import PreSurgeryConsultation

class PreSurgeryForm(forms.ModelForm):
    class Meta:
        model = PreSurgeryConsultation
        exclude = ('service',)