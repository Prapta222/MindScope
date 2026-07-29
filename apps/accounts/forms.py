from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User


class RegisterForm(UserCreationForm):

    class Meta:

        model = User

        fields = [
            "username",
            "email",
            "full_name",
            "birth_date",
            "city",
            "occupation",
            "gender",
            "wellness_goal",
        ]

        widgets = {

            "full_name": forms.TextInput(
                attrs={
                    "placeholder": "Your full name"
                }
            ),

            "birth_date": forms.DateInput(
                attrs={
                    "type": "date"
                }
            ),

            "city": forms.TextInput(
                attrs={
                    "placeholder": "Your city"
                }
            ),

            "occupation": forms.TextInput(
                attrs={
                    "placeholder": "Student / Engineer / Other"
                }
            ),

            "wellness_goal": forms.Textarea(
                attrs={
                    "rows": 3,
                    "placeholder": "Example: Reduce stress, improve sleep, build healthy habits"
                }
            )

        }

    def __init__(self, *args, **kwargs):

        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs["class"] = "form-control"

        self.fields["username"].widget.attrs["placeholder"] = "Username"
        self.fields["email"].widget.attrs["placeholder"] = "Email"
        self.fields["password1"].widget.attrs["placeholder"] = "Password"
        self.fields["password2"].widget.attrs["placeholder"] = "Confirm Password"