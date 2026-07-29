from django.db import models
from django.contrib.auth import get_user_model


User = get_user_model()


class WellnessScore(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    stress_score = models.IntegerField(default=0)

    mood_score = models.IntegerField(default=0)

    habit_score = models.IntegerField(default=0)

    overall_score = models.IntegerField(default=0)

    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return self.user.username