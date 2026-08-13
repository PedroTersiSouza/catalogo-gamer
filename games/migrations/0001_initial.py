from django.db import migrations, models
import django.core.validators
import django.db.models.deletion


class Migration(migrations.Migration):
    initial = True

    dependencies = []

    operations = [
        migrations.CreateModel(
            name="Game",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("title", models.CharField(max_length=200)),
                ("developer", models.CharField(max_length=150)),
                ("release_date", models.DateField()),
                ("genres", models.CharField(help_text="Ex.: RPG, Ação, Aventura", max_length=250)),
                ("release_platforms", models.CharField(help_text="Ex.: PC, PS5, Xbox", max_length=250)),
                ("is_beatable", models.BooleanField(default=True)),
                ("global_rating", models.DecimalField(blank=True, decimal_places=1, max_digits=4, null=True, validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(100)], help_text="Nota global em escala de 0 a 100.")),
                ("cover_url", models.URLField(blank=True)),
                ("status", models.CharField(choices=[("WANT", "Quero jogar"), ("PLAYING", "Jogando"), ("PAUSED", "Pausei"), ("COMPLETED", "Zerado")], default="WANT", max_length=20)),
                ("ownership_format", models.CharField(choices=[("DIGITAL", "Mídia digital"), ("PHYSICAL", "Mídia física"), ("NONE", "Não tenho / Não comprei")], default="NONE", max_length=20)),
                ("owned_platform", models.CharField(blank=True, choices=[("PC", "PC"), ("PS5", "PlayStation 5"), ("PS4", "PlayStation 4"), ("XBOX_SERIES", "Xbox Series X/S"), ("XBOX_ONE", "Xbox One"), ("SWITCH", "Nintendo Switch"), ("SWITCH_2", "Nintendo Switch 2"), ("OTHER", "Outra")], max_length=20)),
                ("created_at", models.DateTimeField(auto_now_add=True)),
                ("updated_at", models.DateTimeField(auto_now=True)),
            ],
            options={"ordering": ["-updated_at", "title"], "verbose_name": "Jogo", "verbose_name_plural": "Jogos"},
        ),
        migrations.CreateModel(
            name="Review",
            fields=[
                ("id", models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name="ID")),
                ("finished_date", models.DateField()),
                ("time_to_beat_minutes", models.PositiveIntegerField(help_text="Ex.: 150 = 2h30.", verbose_name="Tempo para zerar (minutos)")),
                ("rating", models.DecimalField(decimal_places=1, max_digits=2, validators=[django.core.validators.MinValueValidator(0), django.core.validators.MaxValueValidator(5)])),
                ("review_text", models.TextField()),
                ("game", models.OneToOneField(on_delete=models.deletion.CASCADE, related_name="review", to="games.game")),
            ],
            options={"verbose_name": "Análise", "verbose_name_plural": "Análises"},
        ),
    ]
