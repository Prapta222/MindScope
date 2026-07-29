from django import forms
from .models import GameResult



class GameResultForm(forms.ModelForm):

    class Meta:

        model = GameResult

        fields = [

            "game_name",
            "score",
            "accuracy",
            "reaction_time",
            "mistakes"

        ]