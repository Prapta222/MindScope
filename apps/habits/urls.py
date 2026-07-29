from django.urls import path
from . import views


urlpatterns = [

    path(
        "",
        views.habit_home,
        name="habits"
    ),
    
    path(
    "complete/<int:id>/",
    views.complete_habit,
    name="complete_habit"
    ),

]