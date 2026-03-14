from django import forms
from .models import book, bookOfTheYear, author

class MyModelForm(forms.ModelForm):
    class Meta:
        model = author
        fields = "__all__"
        '''
        Option 1 : take all the feilds
        fields = "__all__"
        Option 2 : Exlude feilds
        exlude  = ['feild1' , 'feild 2']
        Option 3 : Include feils
        feilds = (''field1'', 'fiels2')
        '''