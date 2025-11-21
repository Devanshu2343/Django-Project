from django import forms
from .models import VisitRequest


class VisitRequestForm(forms.ModelForm):
    """Property visit request form"""
    
    class Meta:
        model = VisitRequest
        fields = ['preferred_date', 'preferred_time', 'message']
        widgets = {
            'preferred_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'preferred_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'message': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Any additional message for the agent...'}),
        }
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Set minimum date to today
        from datetime import date
        self.fields['preferred_date'].widget.attrs['min'] = date.today().isoformat()

