from django import forms


class AssessmentForm(forms.Form):

    def __init__(self, questions, *args, **kwargs):

        super().__init__(*args, **kwargs)


        for question in questions:

            self.fields[str(question.id)] = forms.ModelChoiceField(

                queryset=question.choices.all(),

                widget=forms.RadioSelect,

                empty_label=None,

                label=question.text

            )