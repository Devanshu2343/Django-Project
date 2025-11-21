from django import forms
from .models import Property, PropertyImage, PropertyType


class PropertyForm(forms.ModelForm):
    """Property creation/editing form"""
    
    class Meta:
        model = Property
        fields = [
            'title', 'description', 'price', 'address', 'latitude', 'longitude',
            'property_type', 'status', 'bedrooms', 'bathrooms', 'size', 'is_featured'
        ]
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 5}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'latitude': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.000001'}),
            'longitude': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.000001'}),
            'property_type': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'bedrooms': forms.NumberInput(attrs={'class': 'form-control'}),
            'bathrooms': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.1'}),
            'size': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'is_featured': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }




class PropertySearchForm(forms.Form):
    """Property search and filter form"""
    search = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Search properties...'})
    )
    min_price = forms.DecimalField(
        required=False,
        max_digits=12,
        decimal_places=2,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Min Price', 'step': '0.01'})
    )
    max_price = forms.DecimalField(
        required=False,
        max_digits=12,
        decimal_places=2,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Max Price', 'step': '0.01'})
    )
    property_type = forms.ModelChoiceField(
        required=False,
        queryset=PropertyType.objects.all(),
        widget=forms.Select(attrs={'class': 'form-control'}),
        empty_label='All Types'
    )
    bedrooms = forms.IntegerField(
        required=False,
        min_value=0,
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'Min Bedrooms'})
    )
    status = forms.ChoiceField(
        required=False,
        choices=[('', 'All Statuses')] + Property.STATUS_CHOICES,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    location = forms.CharField(
        required=False,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Location/Address'})
    )

