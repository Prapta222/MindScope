from datetime import timedelta

from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.db.models import Avg, Count

from apps.assessment.models import Result
from apps.checkin.models import DailyCheckIn
from apps.journal.models import Journal
from apps.habits.models import Habit, HabitLog
from apps.games.models import GameResult

from .services import (
    calculate_wellness_score,
    weekly_summary,
    monthly_summary,
)

from .charts import (
    assessment_chart,
    mood_chart,
    stress_chart,
    energy_chart,
    sleep_chart,
    water_chart,
    habit_chart,
    journal_chart,
    reaction_chart,
    memory_chart,
    mood_distribution,
    assessment_distribution,
)


@login_required
def dashboard(request):

    today = timezone.now().date()

    last30 = today - timedelta(days=30)

    assessments = Result.objects.filter(
        user=request.user
    )

    checkins = DailyCheckIn.objects.filter(
        user=request.user
    )

    journals = Journal.objects.filter(
        user=request.user
    )

    habits = Habit.objects.filter(
        user=request.user
    )

    habit_logs = HabitLog.objects.filter(
        habit__user=request.user
    )
    
    games = GameResult.objects.filter(
    session__user=request.user

    )

    latest_assessment = assessments.order_by(
        "-created_at"
    ).first()

    latest_checkin = checkins.order_by(
        "-created"
    ).first()

    latest_game = games.order_by(
        "-created_at"
    ).first()

    habit_completion = 0

    if habit_logs.exists():

        total = habit_logs.count()

        completed = habit_logs.filter(
            completed=True
        ).count()

        habit_completion = round(
            completed * 100 / total,
            1
        )

    journal_words = 0

    for journal in journals:

        journal_words += len(
            journal.content.split()
        )

    overview = {

        "assessment_count": assessments.count(),

        "checkin_count": checkins.count(),

        "journal_count": journals.count(),

        "habit_count": habits.count(),

        "game_count": games.count(),

        "journal_words": journal_words,

        "habit_completion": habit_completion,

        "latest_assessment": latest_assessment,

        "latest_checkin": latest_checkin,

        "latest_game": latest_game,

    }

    context = {

        "overview": overview,

        "wellness": calculate_wellness_score(
            request.user
        ),

        "weekly": weekly_summary(
            request.user
        ),

        "monthly": monthly_summary(
            request.user
        ),

        "assessment_chart": assessment_chart(
            request.user
        ),

        "mood_chart": mood_chart(
            request.user
        ),

        "stress_chart": stress_chart(
            request.user
        ),

        "energy_chart": energy_chart(
            request.user
        ),

        "sleep_chart": sleep_chart(
            request.user
        ),

        "water_chart": water_chart(
            request.user
        ),

        "habit_chart": habit_chart(
            request.user
        ),

        "journal_chart": journal_chart(
            request.user
        ),

        "reaction_chart": reaction_chart(
            request.user
        ),

        "memory_chart": memory_chart(
            request.user
        ),

        "mood_distribution": mood_distribution(
            request.user
        ),

        "assessment_distribution": assessment_distribution(
            request.user
        ),

    }

    return render(

        request,

        "timeline/dashboard.html",

        context

    )


@login_required
def weekly(request):

    context = {

        "summary": weekly_summary(
            request.user
        )

    }

    return render(

        request,

        "timeline/weekly.html",

        context

    )


@login_required
def monthly(request):

    context = {

        "summary": monthly_summary(
            request.user
        )

    }

    return render(

        request,

        "timeline/monthly.html",

        context

    )


@login_required
def export(request):

    return render(

        request,

        "timeline/export.html"

    )