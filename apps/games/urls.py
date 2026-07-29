from django.urls import path
from . import views

urlpatterns = [

    path("", views.games_home, name="games"),

    

    path("memory/", views.memory_game, name="memory_game"),

    path("reaction/", views.reaction_game, name="reaction_game"),

    path("pattern/", views.pattern_game, name="pattern_game"),

    path("color/", views.color_game, name="color_game"),

    path("number/", views.number_game, name="number_game"),

    path(
    "save-memory/",
    views.save_memory_result,
    name="save_memory_result",
    ),
    path(
    "save-reaction/",
    views.save_reaction_result,
    name="save_reaction_result"
    ),
    path(
    "save-pattern/",
    views.save_pattern_result,
    name="save_pattern_result"
    ),
    path(
    "save-color/",
    views.save_color_result,
    name="save_color_result",
    ),
]