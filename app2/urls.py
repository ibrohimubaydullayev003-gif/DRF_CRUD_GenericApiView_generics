from django.urls import path
from .views import *

urlpatterns = [
    path('books/', BookListAPIView.as_view()),
    path('books/create/', BookCreateAPIView.as_view()),
    path('books/<int:id>/', BookRetrieveAPIView.as_view()),
    path('books/<int:id>/update/', BookUpdateAPIView.as_view()),
    path('books/<int:id>/delete/', BookDestroyAPIView.as_view()),
]