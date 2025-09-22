from django.urls import path
from .views import (
    home, login_view, signup_view, dashboard_view, logout_view,
    PeopleListView, PersonCreateView, PersonDeleteView,
    PersonDetailView, PersonUpdateView
)

urlpatterns = [

    # Authentication
    path("", home, name="home"),
    path("login.html", login_view, name="login"),
    path("signup.html", signup_view, name="signup"),
    path("dashboard.html", dashboard_view, name="dashboard"),
    path("logout/", logout_view, name="logout"),

    # people CRUD
    path("people/", PeopleListView.as_view(), name="person_list"),
    path("people/add", PersonCreateView.as_view(), name="person_create"),
    path("person/<int:pk>", PersonDetailView.as_view(), name="person_detail"),
    path("person/<int:pk>/edit", PersonUpdateView.as_view(), name="person_update"),
    path("person/<int:pk>/delete", PersonDeleteView.as_view(), name="person_delete"),
]
