from django import forms

from core.models import CustomUser


class UserRegisterForm(forms.ModelForm):
    class Meta:
        model = CustomUser
        fields = [
            "username",
            "email",
            "first_name",
            "last_name",
            "phone_number",
            "birth_date",
            # "profile_image",
            "bio",
        ]
