from datetime import date
from django.core.exceptions import ValidationError
from django.test import TestCase
from games.models import Game, Review


class GameModelTests(TestCase):
    def make_game(self, **kwargs):
        data = {
            "title": "Jogo Teste",
            "developer": "Estúdio Teste",
            "release_date": date(2020, 1, 1),
            "genres": "RPG",
            "release_platforms": "PC",
            "status": Game.Status.COMPLETED,
            "ownership_format": Game.OwnershipFormat.DIGITAL,
            "owned_platform": Game.Platform.PC,
        }
        data.update(kwargs)
        game = Game(**data)
        game.full_clean()
        game.save()
        return game

    def test_review_requires_completed_game(self):
        game = self.make_game(status=Game.Status.PLAYING)
        review = Review(
            game=game,
            finished_date=date(2021, 1, 1),
            time_to_beat_minutes=120,
            rating=4.5,
            review_text="Boa experiência.",
        )
        with self.assertRaises(ValidationError):
            review.full_clean()

    def test_rating_cannot_exceed_five(self):
        game = self.make_game()
        review = Review(
            game=game,
            finished_date=date(2021, 1, 1),
            time_to_beat_minutes=120,
            rating=5.1,
            review_text="Teste.",
        )
        with self.assertRaises(ValidationError):
            review.full_clean()

    def test_finished_date_cannot_precede_release(self):
        game = self.make_game()
        review = Review(
            game=game,
            finished_date=date(2019, 1, 1),
            time_to_beat_minutes=120,
            rating=4.0,
            review_text="Teste.",
        )
        with self.assertRaises(ValidationError):
            review.full_clean()

    def test_none_ownership_cannot_have_platform(self):
        game = Game(
            title="Jogo",
            developer="Dev",
            release_date=date(2020, 1, 1),
            genres="RPG",
            release_platforms="PC",
            status=Game.Status.WANT,
            ownership_format=Game.OwnershipFormat.NONE,
            owned_platform=Game.Platform.PC,
        )
        with self.assertRaises(ValidationError):
            game.full_clean()
