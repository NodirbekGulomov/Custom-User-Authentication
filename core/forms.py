from django.contrib.auth import get_user_model
from django import forms
from django.contrib.auth.forms import UserCreationForm

from core.models import CustomUser

User = get_user_model()


class CustomUserCreationForm(UserCreationForm):

    class Meta:
        model = User
        fields = (
            "username",
            "email",
            "first_name",
            "last_name",
            "phone_number",
            "birth_date",
            "profile_image",
            "bio",
        )

        widgets = {
            "birth_date": forms.DateInput(
                attrs={
                    "type": "date",
                }
            )
        }


class UserProfileForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = [
            "email",
            "first_name",
            "last_name",
            "phone_number",
            "birth_date",
            "profile_image",
            "bio",
        ]
