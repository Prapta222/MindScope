from apps.assessment.models import Result
from apps.checkin.models import DailyCheckIn
from apps.journal.models import Journal
from apps.habits.models import HabitLog
from apps.games.models import GameResult

from django.utils.timezone import now



def assessment_recommendation(user):

    recommendations = []


    result = Result.objects.filter(
        user=user
    ).order_by(
        "-created_at"
    ).first()


    if result:

        if result.score >= 80:

            recommendations.append(
                "Your stress level seems high. Try meditation and relaxation exercises."
            )

        elif result.score >= 50:

            recommendations.append(
                "Maintain a balanced routine with exercise and proper sleep."
            )

        else:

            recommendations.append(
                "Great mental balance. Continue your healthy habits."
            )


    else:

        recommendations.append(
            "Complete an assessment to understand your mental state better."
        )


    return recommendations





def mood_recommendation(user):

    recommendations = []


    moods = DailyCheckIn.objects.filter(
        user=user
    ).order_by(
        "-created"
    )[:3]


    if len(moods) == 3:


        mood_list = [
            m.mood for m in moods
        ]


        if all(
            m in ["Sad", "Anxious", "Angry"]
            for m in mood_list
        ):

            recommendations.append(
                "You have been feeling low recently. Try journaling or talking with someone."
            )


        else:

            recommendations.append(
                "Your mood is improving. Keep maintaining your routine."
            )


    else:

        recommendations.append(
            "Track your mood daily for better insights."
        )


    return recommendations





def journal_recommendation(user):

    recommendations = []


    today = now().date()


    exists = Journal.objects.filter(
        user=user,
        created_at__date=today
    ).exists()


    if exists:

        recommendations.append(
            "Great job maintaining your journaling habit."
        )

    else:

        recommendations.append(
            "Write today's journal entry to reflect on your feelings."
        )


    return recommendations





def habit_recommendation(user):

    recommendations = []


    habits = HabitLog.objects.filter(
        habit__user=user
    )


    if habits.exists():

        completed = habits.filter(
            completed=True
        ).count()


        total = habits.count()


        percentage = (
            completed / total
        ) * 100


        if percentage < 40:

            recommendations.append(
                "Focus on completing your daily habits."
            )


        elif percentage >= 80:

            recommendations.append(
                "Excellent habit consistency. Keep it up!"
            )


        else:

            recommendations.append(
                "Try improving your daily routine."
            )


    else:

        recommendations.append(
            "Create habits to build a healthier lifestyle."
        )


    return recommendations



def game_recommendation(user):

    recommendations = []


    game = GameResult.objects.filter(
        session__user=user
    ).order_by(
        "-created_at"
    ).first()


    if game:


        if (
            game.reaction_time
            and game.reaction_time > 600
        ):

            recommendations.append(
                "Practice Reaction Test to improve response speed."
            )


        elif game.score < 70:

            recommendations.append(
                "Try Memory and Pattern Recall games to improve cognitive skills."
            )


        else:

            recommendations.append(
                "Your cognitive performance is good. Keep practicing."
            )


    else:

        recommendations.append(
            "Play brain games to analyze cognitive performance."
        )


    return recommendations



def wellness_recommendation():

    return [

        "Take regular breaks during work or study.",

        "Practice breathing exercises.",

        "Maintain a regular sleep schedule.",

        "Reduce excessive screen time."

    ]





def overall_recommendation(user):

    recommendations = {}


    recommendations["Mental State"] = assessment_recommendation(user)

    recommendations["Mood"] = mood_recommendation(user)

    recommendations["Journal"] = journal_recommendation(user)

    recommendations["Habits"] = habit_recommendation(user)

    recommendations["Brain Games"] = game_recommendation(user)

    recommendations["Wellness Tips"] = wellness_recommendation()


    return recommendations