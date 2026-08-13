from django import forms
from .models import Game, Review


class GameAdminForm(forms.ModelForm):
    class Meta:
        model = Game
        fields = "__all__"
        widgets = {
            "global_rating": forms.NumberInput(
                attrs={
                    "min": "0",
                    "max": "100",
                    "step": "0.1",
                }
            ),
        }

    def clean(self):
        cleaned = super().clean()
        ownership = cleaned.get("ownership_format")

        if ownership == Game.OwnershipFormat.NONE:
            cleaned["owned_platform"] = ""

        return cleaned


class ReviewAdminForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = "__all__"
        widgets = {
            "finished_date": forms.DateInput(
                attrs={"type": "date"}
            ),
            "rating": forms.NumberInput(
                attrs={
                    "min": "0",
                    "max": "5",
                    "step": "0.1",
                }
            ),
            "review_text": forms.Textarea(
                attrs={"rows": 6}
            ),
        }

    def clean_rating(self):
        rating = self.cleaned_data.get("rating")

        if rating is not None and not (0 <= rating <= 5):
            raise forms.ValidationError(
                "A nota pessoal deve estar entre 0.0 e 5.0."
            )

        return rating

    def clean(self):
        cleaned = super().clean()
        game = cleaned.get("game")

        if game and game.status != Game.Status.COMPLETED:
            raise forms.ValidationError(
                "A análise só pode ser salva quando o jogo estiver marcado como 'Zerado'."
            )

        if (
            game
            and cleaned.get("finished_date")
            and cleaned["finished_date"] < game.release_date
        ):
            self.add_error(
                "finished_date",
                "A data de conclusão não pode ser anterior ao lançamento."
            )

        return cleaned