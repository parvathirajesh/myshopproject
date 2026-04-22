from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms

from shop.models import Product, Category


class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username','email','password1','password2','first_name','last_name')

    #     to delete the extra text in the form
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)

        for field in self.fields.values():
            field.help_text = None



class LoginForm(forms.Form):
    username = forms.CharField(max_length = 30)
    password =  forms.CharField(widget=forms.PasswordInput)


class AddProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = '__all__'

class AddCategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = '__all__'

class AddStockForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['stock']