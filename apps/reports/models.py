# from django.db import models
# from django.conf import settings



# class WellnessReport(models.Model):

#     user = models.ForeignKey(
#     settings.AUTH_USER_MODEL,
#     on_delete=models.CASCADE
# )


#     overall_score = models.IntegerField(
#         default=0
#     )


#     assessment_score = models.IntegerField(
#         default=0
#     )


#     mood_score = models.IntegerField(
#         default=0
#     )


#     habit_score = models.IntegerField(
#         default=0
#     )


#     game_score = models.IntegerField(
#         default=0
#     )


#     recommendation = models.TextField(
#         blank=True
#     )


#     created_at = models.DateTimeField(
#         auto_now_add=True
#     )


#     def __str__(self):

#         return f"{self.user.username} Report"