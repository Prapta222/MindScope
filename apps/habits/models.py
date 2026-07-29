from django.db import models
from django.conf import settings


class Habit(models.Model):

    HABIT_TYPES = [
        ("Sleep", "Sleep"),
        ("Exercise", "Exercise"),
        ("Water", "Water"),
        ("Study", "Study"),
        ("Meditation", "Meditation"),
        ("Work", "Work"),
        ("Social", "Social"),
        ("Reading", "Reading"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    habit_type = models.CharField(
        max_length=50,
        choices=HABIT_TYPES
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    active = models.BooleanField(
        default=True
    )

    class Meta:

        ordering = ["habit_type"]

        unique_together = ["user", "habit_type"]

    def __str__(self):

        return f"{self.user.username} - {self.habit_type}"


class HabitLog(models.Model):

    habit = models.ForeignKey(
        Habit,
        on_delete=models.CASCADE,
        related_name="logs"
    )

    date = models.DateField()

    completed = models.BooleanField(
        default=False
    )

    class Meta:

        ordering = ["-date"]

        unique_together = ["habit", "date"]

    def __str__(self):

        return f"{self.habit.habit_type} - {self.date}"