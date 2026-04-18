from django.urls import path
from .views import *

urlpatterns = [
    path('categories/', CategoryListCreateAPIView.as_view(), name='categories'),
    path('categories/<int:pk>/', CategoryDetailAPIView.as_view(), name='category-detail'),
    path('books/', BookListCreateAPIView.as_view(), name='books'),
    path('books/<int:pk>/', BookDetailAPIView.as_view(), name='book-detail'),
    path('register/', RegisterView.as_view(), name='register')
]