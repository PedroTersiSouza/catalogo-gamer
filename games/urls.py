from django.urls import path
from . import views

app_name = "games"

urlpatterns = [
    path("", views.index, name="index"),
    path("jogo/<int:pk>/", views.detail, name="detail"),
]
