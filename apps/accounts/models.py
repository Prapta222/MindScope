from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    bio = models.TextField(
        blank=True
    )

    profile_image = models.ImageField(
        upload_to="profiles/",
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )


    full_name = models.CharField(
        max_length=100,
        blank=True
    )


    birth_date = models.DateField(
        blank=True,
        null=True
    )


    city = models.CharField(
        max_length=100,
        blank=True
    )


    occupation = models.CharField(
        max_length=100,
        blank=True
    )


    GENDER_CHOICES = [

        ("male", "Male"),

        ("female", "Female"),

        ("other", "Other"),

    ]


    gender = models.CharField(
        max_length=20,
        choices=GENDER_CHOICES,
        blank=True
    )


    wellness_goal = models.CharField(
        max_length=200,
        blank=True
    )


    def __str__(self):

        return self.username