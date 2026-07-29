from apps.checkin.models import DailyCheckIn
from apps.journal.models import Journal
from apps.habits.models import Habit
from apps.games.models import GameResult
from apps.assessment.models import Result


def calculate_checkin_score(user):

    return 0


def calculate_habit_score(user):

    return 0


def calculate_game_score(user):

    return 0


def calculate_assessment_score(user):

    return 0


def calculate_journal_score(user):

    return 0


def calculate_overall_score(user):

    return {

        "overall":0,

        "checkin":0,

        "habits":0,

        "games":0,

        "journal":0,

        "assessment":0

    }