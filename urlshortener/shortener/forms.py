from django import forms

from .models import ShortURL


class ShortURLForms(forms.Form):
    class Meta:
        model = ShortURL
        fields = ('original_url',)
        widgets = {'original_url': forms.URLField()}
