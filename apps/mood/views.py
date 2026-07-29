from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from .models import MoodLog
from .forms import MoodForm

from django.contrib.auth.decorators import login_required

@login_required
def mood_home(request):

    moods = MoodLog.objects.filter(
        user=request.user
    ).order_by(
        "-date"
    )


    if request.method == "POST":

        form = MoodForm(request.POST)

        if form.is_valid():

            mood = form.save(commit=False)

            mood.user = request.user

            mood.save()

            return redirect("mood")


    else:

        form = MoodForm()


    return render(
        request,
        "mood/home.html",
        {
            "form":form,
            "moods":moods
        }
    )