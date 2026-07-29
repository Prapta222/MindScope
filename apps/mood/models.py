from django.db import models
from django.conf import settings


class MoodLog(models.Model):

    MOOD_CHOICES = [

        ("😊","Happy"),
        ("😐","Normal"),
        ("😢","Sad"),
        ("😡","Angry"),
        ("😴","Tired"),
        ("😍","Excited"),

    ]


    user = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.CASCADE
)

    emoji = models.CharField(
        max_length=10,
        choices=MOOD_CHOICES
    )

    note = models.TextField(
        blank=True
    )

    date = models.DateField(
        auto_now_add=True
    )


    def __str__(self):

        return f"{self.user.username} - {self.emoji}"