from .services import (
    calculate_wellness_score,
    get_assessment_chart,
    get_assessment_distribution,
    get_energy_chart,
    get_game_performance,
    get_habit_completion_chart,
    get_journal_activity,
    get_mood_chart,
    get_mood_distribution,
    get_sleep_chart,
    get_stress_chart,
    get_water_chart,
    get_word_count_trend,
)


def assessment_chart(user):

    data = get_assessment_chart(user)

    return {
        "type": "line",
        "title": "Assessment Trend",
        "labels": data["labels"],
        "datasets": [
            {
                "label": "Assessment Score",
                "data": data["values"],
                "fill": False,
                "tension": 0.4,
            }
        ],
    }


def mood_chart(user):

    data = get_mood_chart(user)

    return {
        "type": "line",
        "title": "Mood Trend",
        "labels": data["labels"],
        "datasets": [
            {
                "label": "Mood",
                "data": data["values"],
                "fill": False,
                "tension": 0.4,
            }
        ],
    }


def stress_chart(user):

    data = get_stress_chart(user)

    return {
        "type": "line",
        "title": "Stress Trend",
        "labels": data["labels"],
        "datasets": [
            {
                "label": "Stress",
                "data": data["values"],
                "fill": False,
                "tension": 0.4,
            }
        ],
    }


def energy_chart(user):

    data = get_energy_chart(user)

    return {
        "type": "line",
        "title": "Energy Trend",
        "labels": data["labels"],
        "datasets": [
            {
                "label": "Energy",
                "data": data["values"],
                "fill": False,
                "tension": 0.4,
            }
        ],
    }


def sleep_chart(user):

    data = get_sleep_chart(user)

    return {
        "type": "line",
        "title": "Sleep Hours",
        "labels": data["labels"],
        "datasets": [
            {
                "label": "Sleep",
                "data": data["values"],
                "fill": False,
                "tension": 0.4,
            }
        ],
    }


def water_chart(user):

    data = get_water_chart(user)

    return {
        "type": "bar",
        "title": "Water Intake",
        "labels": data["labels"],
        "datasets": [
            {
                "label": "Water Glasses",
                "data": data["values"],
            }
        ],
    }


def habit_chart(user):

    data = get_habit_completion_chart(user)

    return {
        "type": "bar",
        "title": "Habit Completion",
        "labels": data["labels"],
        "datasets": [
            {
                "label": "Completion %",
                "data": data["values"],
            }
        ],
    }


def journal_chart(user):

    data = get_journal_activity(user)

    return {
        "type": "bar",
        "title": "Journal Activity",
        "labels": data["labels"],
        "datasets": [
            {
                "label": "Entries",
                "data": data["values"],
            }
        ],
    }


def word_count_chart(user):

    data = get_word_count_trend(user)

    return {
        "type": "line",
        "title": "Journal Word Count",
        "labels": data["labels"],
        "datasets": [
            {
                "label": "Words",
                "data": data["values"],
                "fill": False,
                "tension": 0.4,
            }
        ],
    }


def mood_distribution_chart(user):

    data = get_mood_distribution(user)

    return {
        "type": "pie",
        "title": "Mood Distribution",
        "labels": data["labels"],
        "datasets": [
            {
                "data": data["values"],
            }
        ],
    }


def assessment_distribution_chart(user):

    data = get_assessment_distribution(user)

    return {
        "type": "doughnut",
        "title": "Assessment Distribution",
        "labels": data["labels"],
        "datasets": [
            {
                "data": data["values"],
            }
        ],
    }


def game_performance_chart(user):

    data = get_game_performance(user)

    return {
        "type": "radar",
        "title": "Brain Game Performance",
        "labels": data["labels"],
        "datasets": [
            {
                "label": "Average Score",
                "data": data["values"],
            }
        ],
    }


def wellness_chart(user):

    data = calculate_wellness_score(user)

    return {
        "score": data["score"],
        "status": data["status"],
    }


def build_dashboard_charts(user):

    return {

        "assessment": assessment_chart(user),

        "mood": mood_chart(user),

        "stress": stress_chart(user),

        "energy": energy_chart(user),

        "sleep": sleep_chart(user),

        "water": water_chart(user),

        "habit": habit_chart(user),

        "journal": journal_chart(user),

        "word_count": word_count_chart(user),

        "mood_distribution": mood_distribution_chart(user),

        "assessment_distribution": assessment_distribution_chart(user),

        "game_performance": game_performance_chart(user),

        "wellness": wellness_chart(user),

    }
def reaction_chart(user):

    data = get_game_performance(user)

    return {
        "type": "line",
        "title": "Reaction Test Performance",
        "labels": data["labels"],
        "datasets": [
            {
                "label": "Reaction Time",
                "data": data["values"],
                "fill": False,
                "tension": 0.4,
            }
        ],
    }


def memory_chart(user):

    data = get_game_performance(user)

    return {
        "type": "line",
        "title": "Memory Game Performance",
        "labels": data["labels"],
        "datasets": [
            {
                "label": "Memory Score",
                "data": data["values"],
                "fill": False,
                "tension": 0.4,
            }
        ],
    }


def mood_distribution(user):

    return mood_distribution_chart(user)


def assessment_distribution(user):

    return assessment_distribution_chart(user)