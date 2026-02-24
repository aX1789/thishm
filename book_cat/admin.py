from django.contrib import admin

# Register your models here.
from .models import Book


class BookAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "price", "published_date", "is_available")
    list_filter = ("published_date", "is_available") 
    search_fields = ("title", "description")
    ordering = ("-published_date", "title")
    readonly_fields = ("price", "published_date")

admin.site.register(Book, BookAdmin)