from django import forms
from django.core import validators

def checkCapitalName(value):
    if value[0] == value[0].lower():
        raise forms.ValidationError("Name needs to Start Capital Letter")

class MyForm(forms.Form):
    person_name = forms.CharField(validators=[checkCapitalName])
    person_email = forms.EmailField()
    person_input = forms.CharField(widget=forms.Textarea)
    botcatcher = forms.CharField(required=False, widget=forms.HiddenInput,validators=[validators.MaxLengthValidator(0)])
