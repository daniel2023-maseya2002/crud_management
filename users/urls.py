from django.urls import path
from .views import home

#create a urls pattterns to connect hhtps and views
urlpatterns = [
    path('', home, name="home")
]