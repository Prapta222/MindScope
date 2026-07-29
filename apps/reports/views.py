from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from apps.checkin.models import DailyCheckIn
from apps.journal.models import Journal
from apps.habits.models import Habit
from apps.games.models import GameResult
from apps.assessment.models import Result

from .services import calculate_overall_score


@login_required
def report_dashboard(request):

    checkins = DailyCheckIn.objects.filter(
        user=request.user
    )

    journals = Journal.objects.filter(
        user=request.user
    )

    habits = Habit.objects.filter(
        user=request.user
    )

    games = GameResult.objects.filter(
        session__user=request.user
    )

    assessments = Result.objects.filter(
        user=request.user
    )

    scores = calculate_overall_score(
        request.user
    )

    context = {

        "checkins": checkins,
        "journals": journals,
        "habits": habits,
        "games": games,
        "assessments": assessments,
        "scores": scores,

    }

    return render(
        request,
        "reports/dashboard.html",
        context
    )


@login_required
def weekly_report(request):

    return render(
        request,
        "reports/weekly.html"
    )


@login_required
def monthly_report(request):

    return render(
        request,
        "reports/monthly.html"
    )


@login_required
def report_details(request):

    return render(
        request,
        "reports/details.html"
    )