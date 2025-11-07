from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

GENDER_CHOICES = (
    ('male', 'Male'),
    ('female', 'Female'),
)

COUNTRY_CHOICES = (
    ('Uzbekistan', 'Uzbekistan'),
    ('Russia', 'Russia'),
    ('United States', 'United States'),
    ('India', 'India'),
    ('Afganistan', 'Afganistan'),
)

class CustomUserCreationForm(UserCreationForm):
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    email = forms.EmailField(required=True)
    gender = forms.ChoiceField(choices=GENDER_CHOICES, widget=forms.RadioSelect)
    city = forms.CharField(max_length=50, required=True)
    country = forms.ChoiceField(choices=COUNTRY_CHOICES)

    class Meta:
        model = User
        fields = ('username', 'first_name', 'last_name', 'email', 'gender', 'city', 'country', 'password1', 'password2')
