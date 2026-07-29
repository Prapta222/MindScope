from django.db import models
from django.conf import settings


class DailyCheckIn(models.Model):

    MOOD_CHOICES = [

        ("very_happy", "😊 Very Happy"),
        ("happy", "🙂 Happy"),
        ("neutral", "😐 Neutral"),
        ("stressed", "😟 Stressed"),
        ("sad", "😢 Sad"),
        ("angry", "😡 Angry"),
        ("anxious", "😰 Anxious"),

    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    mood = models.CharField(
        max_length=20,
        choices=MOOD_CHOICES
    )

    energy = models.PositiveSmallIntegerField()

    stress = models.PositiveSmallIntegerField()

    sleep_hours = models.DecimalField(
        max_digits=3,
        decimal_places=1
    )

    water_glasses = models.PositiveSmallIntegerField(
        default=0
    )

    note = models.TextField(
        blank=True
    )

    created = models.DateField(
        auto_now_add=True
    )

    updated = models.DateTimeField(
        auto_now=True
    )

    class Meta:

        ordering = ["-created"]

        constraints = [

            models.UniqueConstraint(

                fields=["user", "created"],

                name="one_checkin_per_day"

            )

        ]

    def __str__(self):

        return f"{self.user.username} - {self.created}"