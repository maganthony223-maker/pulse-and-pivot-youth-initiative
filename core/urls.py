from django.urls import path
from . import views
urlpatterns = [
    path("", views.home, name="home"),
    path("programs/<slug:slug>/", views.program_detail, name="program_detail"),
]
