from django.urls import path
from . import views

urlpatterns = [
    path('books/', views.book),
    path('books-class/', views.BookView.as_view())
]