from django import forms
from .models import DailyCheckIn


class CheckInForm(forms.ModelForm):

    class Meta:

        model = DailyCheckIn

        fields = [
            "mood",
            "energy",
            "stress",
            "sleep_hours",
            "water_glasses",
            "note",
        ]

        widgets = {

            "mood": forms.Select(
                attrs={
                    "class": "form-select",
                    "id": "id_mood"
                }
            ),

            "energy": forms.NumberInput(
                attrs={
                    "type": "range",
                    "min": 1,
                    "max": 10,
                    "value": 5,
                    "class": "form-range",
                    "id": "id_energy"
                }
            ),

            "stress": forms.NumberInput(
                attrs={
                    "type": "range",
                    "min": 1,
                    "max": 10,
                    "value": 5,
                    "class": "form-range",
                    "id": "id_stress"
                }
            ),

            "sleep_hours": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "step": "0.5",
                    "min": 0
                }
            ),

            "water_glasses": forms.NumberInput(
                attrs={
                    "class": "form-control",
                    "min": 0
                }
            ),

            "note": forms.Textarea(
                attrs={
                    "class": "form-control",
                    "rows": 4,
                    "placeholder": "How was your day?"
                }
            ),

        }