from django.contrib import admin
from django.urls import path
from bookapp.views import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('books/', bookList),
    path('add-book/', addBookView),
    path('update-book/<int:book_id>', updateBook),
    path('delete-book/<int:book_id>', deleteBook),
]
