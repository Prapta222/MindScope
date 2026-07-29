from django import forms
from .models import Journal


class JournalForm(forms.ModelForm):

    class Meta:

        model = Journal

        fields = [
            "title",
            "content",
            "mood",
            "stress_level",
            "sleep_hours",
            "tags",
        ]

        widgets = {

            "title": forms.TextInput(
                attrs={"class":"form-control"}
            ),

            "content": forms.Textarea(
                attrs={
                    "class":"form-control",
                    "rows":8
                }
            ),

            "mood": forms.Select(
                attrs={"class":"form-select"}
            ),

            "stress_level": forms.NumberInput(
                attrs={
                    "class":"form-control",
                    "min":1,
                    "max":10
                }
            ),

            "sleep_hours": forms.NumberInput(
                attrs={
                    "class":"form-control",
                    "step":"0.5"
                }
            ),

            "tags": forms.TextInput(
                attrs={
                    "class":"form-control",
                    "placeholder":"study,family,exam"
                }
            ),

        }