from django.db import models
from django.conf import settings


class Game(models.Model):

    name = models.CharField(
        max_length=100
    )

    description = models.TextField()

    icon = models.CharField(
        max_length=50
    )

    active = models.BooleanField(
        default=True
    )

    def __str__(self):
        return self.name


class GameSession(models.Model):

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    game = models.ForeignKey(
        Game,
        on_delete=models.CASCADE
    )

    started_at = models.DateTimeField(
        auto_now_add=True
    )

    finished_at = models.DateTimeField(
        null=True,
        blank=True
    )

    def __str__(self):
        return f"{self.user.username} - {self.game.name}"


class GameResult(models.Model):

    session = models.OneToOneField(
        GameSession,
        on_delete=models.CASCADE
    )

    score = models.IntegerField(
        default=0
    )

    accuracy = models.FloatField(
        default=0
    )

    reaction_time = models.FloatField(
        default=0
    )

    mistakes = models.IntegerField(
        default=0
    )

    duration = models.IntegerField(
        default=0
    )

    level = models.IntegerField(
        default=1
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.session.user.username} - {self.session.game.name}"