from django import forms
from .models import MoodLog


class MoodForm(forms.ModelForm):

    class Meta:

        model = MoodLog

        fields = [
            "emoji",
            "note"
        ]

        widgets = {

            "note": forms.Textarea(
                attrs={
                    "placeholder":"Write how you feel..."
                }
            )

        }