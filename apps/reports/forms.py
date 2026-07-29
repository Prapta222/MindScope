from django import forms
from .models import WellnessReport



class ReportForm(forms.ModelForm):

    class Meta:

        model = WellnessReport

        fields = [

            "overall_score",
            "assessment_score",
            "mood_score",
            "habit_score",
            "game_score",
            "recommendation"

        ]