from datetime import timedelta

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from django.utils import timezone

from .forms import HabitForm
from .models import Habit, HabitLog


def calculate_streak(habit):

    streak = 0

    current_day = timezone.localdate()

    while True:

        completed = HabitLog.objects.filter(

            habit=habit,

            date=current_day,

            completed=True

        ).exists()

        if completed:

            streak += 1

            current_day -= timedelta(days=1)

        else:

            break

    return streak



@login_required
def habit_home(request):

    if request.method == "POST":

        form = HabitForm(request.POST)

        if form.is_valid():

            habit = form.save(commit=False)

            habit.user = request.user

            exists = Habit.objects.filter(

                user=request.user,

                habit_type=habit.habit_type

            ).exists()

            if exists:

                messages.warning(

                    request,

                    "You already have this habit."

                )

            else:

                habit.save()

                messages.success(

                    request,

                    "Habit added successfully."

                )

            return redirect("habits")

    else:

        form = HabitForm()


    today = timezone.localdate()


    habits = Habit.objects.filter(

        user=request.user,

        active=True

    )


    completed_count = 0


    for habit in habits:

        log, created = HabitLog.objects.get_or_create(

            habit=habit,

            date=today,

            defaults={

                "completed": False

            }

        )

        habit.today_completed = log.completed

        habit.streak = calculate_streak(habit)

        if log.completed:

            completed_count += 1


    total = habits.count()

    percentage = 0

    if total:

        percentage = round(

            (completed_count / total) * 100

        )


    return render(

        request,

        "habits/home.html",

        {

            "form": form,

            "habits": habits,

            "percentage": percentage,

            "today": today

        }

    )



@login_required
def complete_habit(request, id):

    habit = get_object_or_404(

        Habit,

        id=id,

        user=request.user,

        active=True

    )


    today = timezone.localdate()


    log, created = HabitLog.objects.get_or_create(

        habit=habit,

        date=today,

        defaults={

            "completed": False

        }

    )


    log.completed = not log.completed

    log.save()


    return redirect("habits")