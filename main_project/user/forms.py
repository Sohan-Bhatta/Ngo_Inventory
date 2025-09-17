from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser

class CustomUserCreationForm(UserCreationForm):
    ROLE_CHOICES = [
        (CustomUser.Role.DONOR, 'Donor'),
        (CustomUser.Role.VOLUNTREE, 'Voluntree'),
    ]

    role = forms.ChoiceField(
        choices=ROLE_CHOICES,
        widget=forms.Select,
        required=True
    )

    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = ("username", "email", "role", "password1", "password2" ,"address")

    def save(self, commit=True):
        user = super().save(commit=False)
        # assign role manually
        user.role = self.cleaned_data["role"]
        user.address = self.cleaned_data.get("address")
        if commit:
            user.save()
        return user
