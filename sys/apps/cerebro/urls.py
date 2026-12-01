from django.contrib import admin
from django.urls import path
from .views import *

app_name = "apps.cerebro"

urlpatterns = [
    path('', home, name = "home"),
]