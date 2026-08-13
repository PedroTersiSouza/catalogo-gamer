from django.contrib import admin
from .forms import GameAdminForm, ReviewAdminForm
from .models import Game, Review


class ReviewInline(admin.StackedInline):
    model = Review
    form = ReviewAdminForm
    extra = 0
    max_num = 1
    can_delete = True
    verbose_name = "Análise / conclusão"
    verbose_name_plural = "Análise / conclusão"

    fieldsets = (
        (None, {
            "fields": (
                "finished_date",
                "time_to_beat_minutes",
                "rating",
                "review_text",
            )
        }),
    )


@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    form = GameAdminForm
    inlines = [ReviewInline]

    list_display = (
        "title",
        "developer",
        "status_badge",
        "ownership_badge",
        "release_date",
        "global_rating",
        "updated_at",
    )
    list_filter = ("status", "ownership_format", "is_beatable", "developer")
    search_fields = ("title", "developer", "genres", "release_platforms")
    date_hierarchy = "release_date"
    ordering = ("title",)
    list_per_page = 25

    fieldsets = (
        ("Informações do jogo", {
            "fields": (
                "title",
                "developer",
                "release_date",
                "genres",
                "release_platforms",
                "is_beatable",
                "global_rating",
                "cover_url",
            )
        }),
        ("Minha coleção", {
            "fields": (
                "status",
                "ownership_format",
                "owned_platform",
            )
        }),
        ("Auditoria", {
            "fields": ("created_at", "updated_at"),
            "classes": ("collapse",),
        }),
    )
    readonly_fields = ("created_at", "updated_at")

    class Media:
        js = ("games/dinamico.js",)
        css = {"all": ("games/admin.css",)}

    @admin.display(description="Status")
    def status_badge(self, obj):
        return obj.get_status_display()

    @admin.display(description="Aquisição")
    def ownership_badge(self, obj):
        return obj.get_ownership_format_display()


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    form = ReviewAdminForm
    list_display = ("game", "rating", "finished_date", "formatted_time")
    search_fields = ("game__title", "review_text")
    list_filter = ("rating",)
