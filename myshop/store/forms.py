from django import forms
from .models import Order
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

class Searchform (forms.Form):
    q=forms.CharField(label="",max_length=100,required=False,widget=forms.TextInput(attrs={"class":'form_control me-2',
    "placeholder":"جستوجوی محصول."                                                                                               }))

class OrderForm(forms.ModelForm):
    class Meta:
        model= Order
        fields=['full_name',"phone",'address']
        widgets={
            'address':forms.Textarea(attrs={'rows':3}),
        }

class SignupForm(UserCreationForm):
    email=forms.EmailField(required=False,widget=forms.EmailInput(attrs={'class':'form-control'}))
    class Meta:
        model=User
        fields=['username','email','password1',"password2"]
