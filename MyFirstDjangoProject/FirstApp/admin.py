from django.contrib import admin
from FirstApp.models import author, book, bookOfTheYear
# Register your models here.

admin.site.register(author)
admin.site.register(book)
admin.site.register(bookOfTheYear)
