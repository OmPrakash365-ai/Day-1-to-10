from django import forms

class InputForm(forms.Form):
    firstname = forms.CharField(label='First Name', max_length=30)
    lastname = forms.CharField(label='Last Name', max_length=30)
    rollnumber = forms.IntegerField(help_text='Enter your 6 digit roll number')
    password = forms.CharField(widget=forms.PasswordInput)


#import FormModel from models.py
from .models import FormModel

class Form(forms.ModelForm):
    # specify the name of the model to use
    class Meta:
        model = FormModel
        fields = "__all__"