from django.urls import path
from . import views

urlpatterns = [
    path("", views.random_quote, name="random_quote"),
    path("vote/<int:pk>/<str:action>/", views.vote_quote, name="vote_quote"),
    path("top/", views.top_quotes, name="top_quotes"),
]
