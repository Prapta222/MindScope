from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import WellnessScore


@login_required
def dashboard(request):

    score = WellnessScore.objects.filter(
        user=request.user
    ).last()


    return render(
        request,
        "dashboard/dashboard.html",
        {
            "score": score
        }
    )