from django.shortcuts import get_object_or_404, render
from .models import Game


def index(request):
    games = Game.objects.select_related("review").all()

    context = {
        "games": games,
        "total_games": games.count(),
        "completed_games": games.filter(status=Game.Status.COMPLETED).count(),
        "playing_games": games.filter(status=Game.Status.PLAYING).count(),
        "owned_games": games.exclude(ownership_format=Game.OwnershipFormat.NONE).count(),
    }
    return render(request, "games/index.html", context)


def detail(request, pk):
    game = get_object_or_404(Game.objects.select_related("review"), pk=pk)
    return render(request, "games/detail.html", {"game": game})
