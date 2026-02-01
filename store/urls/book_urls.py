from django.urls import path
from store.controllers.bookController.views import book_list, recommend_books, rate_book

urlpatterns = [
    path('', book_list),
    path('books/', book_list),
    path('books/recommend/', recommend_books),
    path('rate/<int:book_id>/', rate_book),
]
