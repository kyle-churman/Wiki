from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("<str:name>", views.entry, name="entry"),
    path("search/", views.search, name="search"),
    path("new/", views.newpage, name="newpage"),
    path("<str:name>/edit/", views.editpage, name="editpage"),
    path("random_page/", views.random, name="random"),
]
