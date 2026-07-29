from django.db import models
from django.contrib.auth import get_user_model


User = get_user_model()


class Assessment(models.Model):

    title = models.CharField(max_length=200)

    description = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return self.title



class Question(models.Model):

    assessment = models.ForeignKey(
        Assessment,
        on_delete=models.CASCADE,
        related_name="questions"
    )

    text = models.CharField(
        max_length=500
    )


    def __str__(self):
        return f"{self.assessment.title} - {self.text}"



class Choice(models.Model):

    question = models.ForeignKey(
        Question,
        on_delete=models.CASCADE,
        related_name="choices"
    )

    text = models.CharField(
        max_length=200
    )

    score = models.IntegerField(
        default=0
    )


    def __str__(self):
        return self.text



class Result(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    assessment = models.ForeignKey(
        Assessment,
        on_delete=models.CASCADE
    )

    score = models.IntegerField()

    feedback = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )


    def __str__(self):
        return f"{self.user.username} - {self.assessment.title} ({self.score})"