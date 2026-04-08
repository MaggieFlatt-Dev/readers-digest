from django.db import models
from digestapi.models.book import Book
from digestapi.models.category import Category


class BookCategory(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="book_category")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="categories")
    created_at = models.DateTimeField(auto_now_add=True)
  