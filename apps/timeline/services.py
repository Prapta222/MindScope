from datetime import timedelta

from django.db.models import Avg, Count
from django.utils import timezone

from apps.assessment.models import Result
from apps.checkin.models import DailyCheckIn
from apps.journal.models import Journal
from apps.habits.models import Habit, HabitLog
from apps.games.models import GameResult


def calculate_wellness_score(user):

    checkin = (
        DailyCheckIn.objects
        .filter(user=user)
        .order_by("-created")
        .first()
    )

    assessment = (
        Result.objects
        .filter(user=user)
        .order_by("-created_at")
        .first()
    )

    habit_logs = HabitLog.objects.filter(
        habit__user=user
    )

    journals = Journal.objects.filter(
        user=user
    )

    games = GameResult.objects.filter(
        session__user=user
    )

    score = 0

    if checkin:

        score += checkin.energy * 6
        score += (10 - checkin.stress) * 5
        score += min(float(checkin.sleep_hours), 8) * 3
        score += min(checkin.water_glasses, 8)

    if assessment:

        score += max(0, 100 - assessment.score) * 0.2

    if habit_logs.exists():

        completed = habit_logs.filter(
            completed=True
        ).count()

        total = habit_logs.count()

        score += (
            completed / total
        ) * 20

    score += min(
        journals.count(),
        20
    )

    if games.exists():

        avg = games.aggregate(
            Avg("score")
        )["score__avg"] or 0

        score += avg * 0.1

    score = round(
        min(score, 100),
        2
    )

    if score >= 80:

        status = "Excellent"

    elif score >= 60:

        status = "Good"

    elif score >= 40:

        status = "Average"

    else:

        status = "Needs Improvement"

    return {

        "score": score,

        "status": status

    }


def weekly_summary(user):

    today = timezone.now().date()

    start = today - timedelta(days=6)

    checkins = DailyCheckIn.objects.filter(
        user=user,
        created__range=[start, today]
    )

    habits = HabitLog.objects.filter(
        habit__user=user,
        date__range=[start, today]
    )

    journals = Journal.objects.filter(
        user=user,
        created_at__date__range=[start, today]
    )

    games = GameResult.objects.filter(
        session__user=user,
        created_at__date__range=[start, today]
    )

    total = habits.count()

    completed = habits.filter(
        completed=True
    ).count()

    completion = 0

    if total:

        completion = round(
            completed * 100 / total,
            2
        )

    mood = checkins.aggregate(

        energy=Avg("energy"),

        stress=Avg("stress"),

        sleep=Avg("sleep_hours"),

        water=Avg("water_glasses")

    )

    reaction = games.aggregate(

        reaction=Avg("reaction_time")

    )

    return {

        "energy": round(
            mood["energy"] or 0,
            2
        ),

        "stress": round(
            mood["stress"] or 0,
            2
        ),

        "sleep": round(
            mood["sleep"] or 0,
            2
        ),

        "water": round(
            mood["water"] or 0,
            2
        ),

        "habit_completion": completion,

        "journals": journals.count(),

        "games": games.count(),

        "reaction": round(
            reaction["reaction"] or 0,
            2
        )

    }


def monthly_summary(user):

    today = timezone.now().date()

    start = today - timedelta(days=29)

    checkins = DailyCheckIn.objects.filter(
        user=user,
        created__range=[start, today]
    )

    journals = Journal.objects.filter(
        user=user,
        created_at__date__range=[start, today]
    )

    assessments = Result.objects.filter(
        user=user,
        created_at__date__range=[start, today]
    )

    games = GameResult.objects.filter(
        session__user=user,
        created_at__date__range=[start, today]
    )

    habits = HabitLog.objects.filter(
        habit__user=user,
        date__range=[start, today]
    )

    mood = checkins.aggregate(

        energy=Avg("energy"),

        stress=Avg("stress"),

        sleep=Avg("sleep_hours"),

        water=Avg("water_glasses")

    )

    total = habits.count()

    completed = habits.filter(
        completed=True
    ).count()

    completion = 0

    if total:

        completion = round(
            completed * 100 / total,
            2
        )

    return {

        "energy": round(
            mood["energy"] or 0,
            2
        ),

        "stress": round(
            mood["stress"] or 0,
            2
        ),

        "sleep": round(
            mood["sleep"] or 0,
            2
        ),

        "water": round(
            mood["water"] or 0,
            2
        ),

        "journals": journals.count(),

        "assessments": assessments.count(),

        "games": games.count(),

        "habit_completion": completion

    }


def statistics_cards(user):

    return {

        "assessment_count": Result.objects.filter(
            user=user
        ).count(),

        "checkin_count": DailyCheckIn.objects.filter(
            user=user
        ).count(),

        "journal_count": Journal.objects.filter(
            user=user
        ).count(),

        "habit_count": Habit.objects.filter(
            user=user
        ).count(),

        "game_count": GameResult.objects.filter(
            session__user=user
        ).count(),

    }
# ==============================
# PART 2
# CHART FUNCTIONS
# ==============================


def get_assessment_chart(user):

    results = (
        Result.objects
        .filter(user=user)
        .order_by("created_at")
    )

    labels = []
    values = []

    for result in results:

        labels.append(
            result.created_at.strftime("%d %b")
        )

        values.append(
            result.score
        )

    return {

        "labels": labels,
        "values": values

    }



def get_mood_chart(user):

    checkins = (
        DailyCheckIn.objects
        .filter(user=user)
        .order_by("created")
    )

    mood_values = {

        "very_happy": 7,
        "happy": 6,
        "neutral": 5,
        "stressed": 3,
        "sad": 2,
        "angry": 2,
        "anxious": 3,

    }

    labels = []
    values = []

    for item in checkins:

        labels.append(
            item.created.strftime("%d %b")
        )

        values.append(
            mood_values.get(
                item.mood,
                5
            )
        )

    return {

        "labels": labels,
        "values": values

    }



def get_stress_chart(user):

    data = (
        DailyCheckIn.objects
        .filter(user=user)
        .order_by("created")
    )

    labels = []
    values = []

    for item in data:

        labels.append(
            item.created.strftime("%d %b")
        )

        values.append(
            item.stress
        )

    return {

        "labels": labels,
        "values": values

    }



def get_energy_chart(user):

    data = (
        DailyCheckIn.objects
        .filter(user=user)
        .order_by("created")
    )

    labels = []
    values = []

    for item in data:

        labels.append(
            item.created.strftime("%d %b")
        )

        values.append(
            item.energy
        )

    return {

        "labels": labels,
        "values": values

    }



def get_sleep_chart(user):

    data = (
        DailyCheckIn.objects
        .filter(user=user)
        .order_by("created")
    )

    labels = []
    values = []

    for item in data:

        labels.append(
            item.created.strftime("%d %b")
        )

        values.append(
            float(item.sleep_hours)
        )

    return {

        "labels": labels,
        "values": values

    }



def get_water_chart(user):

    data = (
        DailyCheckIn.objects
        .filter(user=user)
        .order_by("created")
    )

    labels = []
    values = []

    for item in data:

        labels.append(
            item.created.strftime("%d %b")
        )

        values.append(
            item.water_glasses
        )

    return {

        "labels": labels,
        "values": values

    }



def get_mood_distribution(user):

    data = (
        DailyCheckIn.objects
        .filter(user=user)
        .values("mood")
        .annotate(
            total=Count("id")
        )
    )

    mood_map = dict(
        DailyCheckIn.MOOD_CHOICES
    )

    labels = []
    values = []

    for item in data:

        labels.append(
            mood_map.get(
                item["mood"],
                item["mood"]
            )
        )

        values.append(
            item["total"]
        )

    return {

        "labels": labels,
        "values": values

    }



def get_assessment_distribution(user):

    results = Result.objects.filter(
        user=user
    )

    low = 0
    medium = 0
    high = 0

    for result in results:

        if result.score < 50:

            low += 1

        elif result.score < 80:

            medium += 1

        else:

            high += 1


    return {

        "labels":[

            "Low",
            "Moderate",
            "High"

        ],

        "values":[

            low,
            medium,
            high

        ]

    }



def get_timeline_data(user):

    events = []


    assessments = Result.objects.filter(
        user=user
    )

    for item in assessments:

        events.append({

            "date":
                item.created_at,

            "title":
                item.assessment.title,

            "type":
                "Assessment",

            "score":
                item.score

        })


    checkins = DailyCheckIn.objects.filter(
        user=user
    )

    for item in checkins:

        events.append({

            "date":
                item.created,

            "title":
                "Daily Check-in",

            "type":
                "Mood",

            "score":
                item.energy

        })


    journals = Journal.objects.filter(
        user=user
    )

    for item in journals:

        events.append({

            "date":
                item.created_at,

            "title":
                item.title,

            "type":
                "Journal",

            "score":
                len(
                    item.content.split()
                )

        })


    habits = HabitLog.objects.filter(
        habit__user=user
    )

    for item in habits:

        events.append({

            "date":
                item.date,

            "title":
                item.habit.habit_type,

            "type":
                "Habit",

            "score":
                100 if item.completed else 0

        })


    games = GameResult.objects.filter(
        session__user=user
    )


    for item in games:

        events.append({

            "date":
                item.created_at,

            "title":
                item.session.game.name,

            "type":
                "Brain Game",

            "score":
                item.score

        })


    events.sort(

        key=lambda x:x["date"]

    )


    return events
# ==============================
# PART 3
# Habit + Journal + Game Charts
# Distribution Charts
# Timeline History
# Achievements
# Dashboard Builder
# ==============================


def get_habit_completion_chart(user):

    today = timezone.now().date()

    labels = []
    values = []

    habits = Habit.objects.filter(
        user=user
    )

    for i in range(6, -1, -1):

        day = today - timedelta(days=i)

        labels.append(
            day.strftime("%a")
        )

        total = HabitLog.objects.filter(
            habit__user=user,
            date=day
        ).count()

        completed = HabitLog.objects.filter(
            habit__user=user,
            date=day,
            completed=True
        ).count()

        if total == 0:

            values.append(0)

        else:

            values.append(
                round(
                    (completed / total) * 100,
                    2
                )
            )

    return {

        "labels": labels,

        "values": values

    }



def get_journal_activity(user):

    today = timezone.now().date()

    labels = []
    values = []


    for i in range(29, -1, -1):

        day = today - timedelta(days=i)

        labels.append(
            day.strftime("%d %b")
        )

        count = Journal.objects.filter(
            user=user,
            created_at__date=day
        ).count()

        values.append(count)


    return {

        "labels": labels,

        "values": values

    }



def get_word_count_trend(user):

    journals = Journal.objects.filter(
        user=user
    ).order_by(
        "created_at"
    )


    labels = []
    values = []


    for journal in journals:

        labels.append(
            journal.created_at.strftime("%d %b")
        )

        values.append(
            len(
                journal.content.split()
            )
        )


    return {

        "labels": labels,

        "values": values

    }



def get_game_performance(user):

    games = GameResult.objects.filter(
        session__user=user
    ).select_related(
        "session",
        "session__game"
    )


    data = {}


    for game in games:

        name = game.session.game.name

        if name not in data:

            data[name] = []


        data[name].append(
            game.score
        )


    labels = []
    values = []


    for name, scores in data.items():

        labels.append(name)

        values.append(
            round(
                sum(scores) / len(scores),
                2
            )
        )


    return {

        "labels": labels,

        "values": values

    }



def get_reaction_chart(user):

    games = GameResult.objects.filter(
        session__user=user
    ).select_related(
        "session__game"
    )


    labels = []
    values = []


    for game in games:

        if game.session.game.name == "Reaction Test":

            labels.append(
                game.created_at.strftime("%d %b")
            )

            values.append(
                game.reaction_time
            )


    return {

        "labels": labels,

        "values": values

    }



def get_memory_chart(user):

    games = GameResult.objects.filter(
        session__user=user
    ).select_related(
        "session__game"
    )


    labels = []
    values = []


    for game in games:

        if "Memory" in game.session.game.name:

            labels.append(
                game.created_at.strftime("%d %b")
            )

            values.append(
                game.score
            )


    return {

        "labels": labels,

        "values": values

    }



def get_mood_distribution(user):

    data = DailyCheckIn.objects.filter(
        user=user
    ).values(
        "mood"
    ).annotate(
        total=Count("id")
    )


    mood_map = dict(
        DailyCheckIn.MOOD_CHOICES
    )


    labels = []
    values = []


    for item in data:

        labels.append(
            mood_map.get(
                item["mood"],
                item["mood"]
            )
        )

        values.append(
            item["total"]
        )


    return {

        "labels": labels,

        "values": values

    }



def get_assessment_distribution(user):

    results = Result.objects.filter(
        user=user
    )


    low = 0
    medium = 0
    high = 0


    for result in results:

        if result.score < 50:

            low += 1

        elif result.score < 80:

            medium += 1

        else:

            high += 1


    return {

        "labels": [

            "Low",

            "Moderate",

            "High"

        ],

        "values": [

            low,

            medium,

            high

        ]

    }



def get_recommendation_history(user):

    history = []


    checkins = DailyCheckIn.objects.filter(
        user=user
    ).order_by(
        "-created"
    )[:20]


    for check in checkins:


        if check.stress >= 8:

            text = (
                "High stress detected. "
                "Try meditation and relaxation exercises"
            )