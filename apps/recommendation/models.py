from django.db import models
from django.conf import settings


class Recommendation(models.Model):
    user = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.CASCADE
)
    condition = models.CharField(max_length=200)
    suggestion = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.condition