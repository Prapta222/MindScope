from django.contrib import admin
from .models import Game
from .models import GameSession
from .models import GameResult


admin.site.register(Game)
admin.site.register(GameSession)
admin.site.register(GameResult)