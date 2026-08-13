from django.core.exceptions import ValidationError
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Game(models.Model):
    class Status(models.TextChoices):
        WANT = "WANT", "Quero jogar"
        PLAYING = "PLAYING", "Jogando"
        PAUSED = "PAUSED", "Pausei"
        COMPLETED = "COMPLETED", "Zerado"

    class OwnershipFormat(models.TextChoices):
        DIGITAL = "DIGITAL", "Mídia digital"
        PHYSICAL = "PHYSICAL", "Mídia física"
        NONE = "NONE", "Não tenho / Não comprei"

    class Platform(models.TextChoices):
        PC = "PC", "PC"
        PS5 = "PS5", "PlayStation 5"
        PS4 = "PS4", "PlayStation 4"
        XBOX_SERIES = "XBOX_SERIES", "Xbox Series X/S"
        XBOX_ONE = "XBOX_ONE", "Xbox One"
        SWITCH = "SWITCH", "Nintendo Switch"
        SWITCH_2 = "SWITCH_2", "Nintendo Switch 2"
        OTHER = "OTHER", "Outra"

    title = models.CharField(max_length=200)
    developer = models.CharField(max_length=150)
    release_date = models.DateField()
    genres = models.CharField(max_length=250, help_text="Ex.: RPG, Ação, Aventura")
    release_platforms = models.CharField(max_length=250, help_text="Ex.: PC, PS5, Xbox")
    is_beatable = models.BooleanField(default=True)
    global_rating = models.DecimalField(
        max_digits=4,
        decimal_places=1,
        null=True,
        blank=True,
        validators=[MinValueValidator(0), MaxValueValidator(100)],
        help_text="Nota global em escala de 0 a 100."
    )
    cover_url = models.URLField(blank=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.WANT)
    ownership_format = models.CharField(
        max_length=20,
        choices=OwnershipFormat.choices,
        default=OwnershipFormat.NONE,
    )
    owned_platform = models.CharField(
        max_length=20,
        choices=Platform.choices,
        blank=True,
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at", "title"]
        verbose_name = "Jogo"
        verbose_name_plural = "Jogos"

    def clean(self):
        if self.ownership_format == self.OwnershipFormat.NONE and self.owned_platform:
            raise ValidationError({
                "owned_platform": "A plataforma adquirida deve ficar vazia quando você não possui o jogo."
            })

    def __str__(self):
        return self.title


class Review(models.Model):
    game = models.OneToOneField(
        Game,
        on_delete=models.CASCADE,
        related_name="review",
        primary_key=False,
    )
    finished_date = models.DateField()
    time_to_beat_minutes = models.PositiveIntegerField(
        verbose_name="Tempo para zerar (minutos)",
        help_text="Ex.: 150 = 2h30.",
    )
    rating = models.DecimalField(
        max_digits=2,
        decimal_places=1,
        validators=[MinValueValidator(0), MaxValueValidator(5)],
    )
    review_text = models.TextField()

    class Meta:
        verbose_name = "Análise"
        verbose_name_plural = "Análises"

    def clean(self):
        errors = {}

        if self.game.status != Game.Status.COMPLETED:
            errors["game"] = "A análise só pode existir quando o jogo estiver marcado como 'Zerado'."

        if self.finished_date and self.game.release_date and self.finished_date < self.game.release_date:
            errors["finished_date"] = "A data de conclusão não pode ser anterior ao lançamento do jogo."

        if errors:
            raise ValidationError(errors)

    @property
    def formatted_time(self):
        hours, minutes = divmod(self.time_to_beat_minutes, 60)
        if hours and minutes:
            return f"{hours}h {minutes}min"
        if hours:
            return f"{hours}h"
        return f"{minutes}min"

    def __str__(self):
        return f"Análise de {self.game.title}"
