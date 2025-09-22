from django.urls import path
from .views import home, login_view, signup_view, dashboard_view, logout_view

#create a urls pattterns to connect hhtps and views
urlpatterns = [
    path("", home, name="home"),
    path("login.html", login_view, name="login"),
    path("signup.html", signup_view, name="signup"),
    path("dashboard.html", dashboard_view, name="dashboard"),
    path("logout/", logout_view, name="login"),
]
