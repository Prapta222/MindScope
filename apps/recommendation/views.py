from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from .services import overall_recommendation


@login_required
def recommendation_home(request):

    recommendations = overall_recommendation(
        request.user
    )


    return render(
        request,
        "recommendation/home.html",
        {
            "recommendations": recommendations
        }
    )