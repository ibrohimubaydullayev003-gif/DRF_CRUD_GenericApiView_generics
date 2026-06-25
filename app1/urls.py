from django.urls import path
from .views import *

urlpatterns = [
    path("1/", ListCreate.as_view()),
    path("2/", UpdateDeleteDetail.as_view()),
]