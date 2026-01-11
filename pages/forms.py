from django import forms
from .models import Client
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Booking

# client registration form
class RegistrationForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ["age", "phone", "address", "state", "city"]
        widgets = {
            
            'age': forms.NumberInput(attrs={'class': 'border rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-gray-900'}),
            'phone': forms.TextInput(attrs={'class': 'border rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-gray-900'}),
            'address': forms.TextInput(attrs={'class': 'border rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-gray-900'}),
            'state': forms.TextInput(attrs={'class': 'border rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-gray-900'}),
            'city': forms.TextInput(attrs={'class': 'border rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-gray-900'}),
        }
# user registration form adopted from django inbuilt user model
class UserForm(UserCreationForm):
    email = forms.EmailField(max_length=50)
    class Meta:
        model = User
        fields = ["first_name", "last_name","username", "email", "password1", "password2"]
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'border rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-gray-900'}),
            'last_name': forms.TextInput(attrs={'class': 'border rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-gray-900'}),
            'email': forms.EmailInput(attrs={'class': 'border rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-gray-900'}),
            'username': forms.TextInput(attrs={'class': 'border rounded px-3 py-2 focus:outline-none focus:ring-2 focus:ring-gray-900'}),
        }

class RentForm(forms.ModelForm):
    class Meta:
        model= Booking
        fields = ["pick_up_date", "drop_off_date", "pick_up_location", "drop_off_location"]

        widgets = {
            'pick_up_date': forms.DateInput(attrs={'type': 'date'}),
            'drop_off_date': forms.DateInput(attrs={'type': 'date'}),
        }
