from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
import json

from .models import Game, GameSession, GameResult


@login_required
def games_home(request):

    game_list = Game.objects.filter(active=True)

    results = GameResult.objects.filter(
        session__user=request.user
    ).select_related(
        "session",
        "session__game"
    ).order_by("-created_at")

    total_games = results.count()

    best_score = results.order_by("-score").first().score if results.exists() else 0

    average_score = (
        round(sum(result.score for result in results) / total_games, 2)
        if total_games > 0
        else 0
    )

    return render(
        request,
        "games/home.html",
        {
            "game_list": game_list,
            "results": results,
            "total_games": total_games,
            "best_score": best_score,
            "average_score": average_score,
        },
    )


@login_required
def memory_game(request):
    return render(request, "games/memory.html")


@login_required
def reaction_game(request):
    return render(request, "games/reaction.html")


@login_required
def number_game(request):
    return render(request, "games/number.html")


@login_required
def color_game(request):
    return render(request, "games/color.html")


@login_required
def pattern_game(request):
    return render(request, "games/pattern.html")


@login_required
def save_memory_result(request):

    if request.method == "POST":

        data = json.loads(request.body)

        game = Game.objects.get(name="Memory Match")

        session = GameSession.objects.create(
            user=request.user,
            game=game
        )

        GameResult.objects.create(
            session=session,
            score=data["score"],
            accuracy=data["accuracy"],
            reaction_time=0,
            mistakes=data["mistakes"],
            duration=data["time"],
            level=1
        )

        return JsonResponse({"success": True})

    return JsonResponse({"success": False})


@login_required
def save_reaction_result(request):

    if request.method == "POST":

        data = json.loads(request.body)

        game = Game.objects.get(name="Reaction Test")

        session = GameSession.objects.create(
            user=request.user,
            game=game
        )

        GameResult.objects.create(
            session=session,
            score=max(0, 1000 - int(data["time"])),
            accuracy=100,
            reaction_time=data["time"],
            mistakes=0,
            duration=0,
            level=1
        )

        return JsonResponse({"success": True})

    return JsonResponse({"success": False})


@login_required
def save_number_result(request):

    if request.method == "POST":

        data = json.loads(request.body)

        game = Game.objects.get(name="Number Memory")

        session = GameSession.objects.create(
            user=request.user,
            game=game
        )

        GameResult.objects.create(
            session=session,
            score=data["score"],
            accuracy=data["accuracy"],
            reaction_time=0,
            mistakes=data["mistakes"],
            duration=0,
            level=1
        )

        return JsonResponse({"success": True})

    return JsonResponse({"success": False})


@login_required
def save_pattern_result(request):

    if request.method == "POST":

        data = json.loads(request.body)

        game = Game.objects.get(name="Pattern Recall")

        session = GameSession.objects.create(
            user=request.user,
            game=game
        )

        GameResult.objects.create(
            session=session,
            score=data["score"],
            accuracy=data["accuracy"],
            reaction_time=0,
            mistakes=data["mistakes"],
            duration=0,
            level=1
        )

        return JsonResponse({"success": True})

    return JsonResponse({"success": False})


@login_required
def save_color_result(request):

    if request.method == "POST":

        data = json.loads(request.body)

        game = Game.objects.get(name="Color Match")

        session = GameSession.objects.create(
            user=request.user,
            game=game
        )

        GameResult.objects.create(
            session=session,
            score=data["score"],
            accuracy=data["accuracy"],
            reaction_time=0,
            mistakes=data["mistakes"],
            duration=0,
            level=1
        )

        return JsonResponse({"success": True})

    return JsonResponse({"success": False})