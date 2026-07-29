from django.db import models
from django.conf import settings


class Journal(models.Model):

    MOOD_CHOICES = [
        ("Happy", "😊 Happy"),
        ("Sad", "😢 Sad"),
        ("Calm", "😌 Calm"),
        ("Anxious", "😰 Anxious"),
        ("Angry", "😡 Angry"),
        ("Excited", "🤩 Excited"),
        ("Neutral", "😐 Neutral"),
    ]

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)

    content = models.TextField()

    mood = models.CharField(
        max_length=20,
        choices=MOOD_CHOICES,
        default="Neutral"
    )

    stress_level = models.IntegerField(default=5)

    sleep_hours = models.DecimalField(
        max_digits=4,
        decimal_places=1,
        default=8.0
    )

    tags = models.CharField(
        max_length=200,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    updated_at = models.DateTimeField(
        auto_now=True
    )

    def __str__(self):
        return self.title
    

@property
def word_count(self):

    return len(self.content.split())
@property
def reading_time(self):

    words = self.word_count

    return max(1, round(words / 200))