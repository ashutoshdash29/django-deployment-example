from django.db import models

# Create your models here.
class author(models.Model):
    auth_name = models.CharField(max_length=30)
    auth_penname = models.CharField(max_length=15,unique=True)
    auth_DOB = models.DateField()
    auth_living = models.BooleanField()
    auth_email = models.EmailField()

    def __str__(self):
        return self.auth_name
    
class book(models.Model):
    book_writer = models.ForeignKey(author, on_delete=models.CASCADE)
    book_title = models.CharField(max_length=50,unique=True)
    book_year = models.IntegerField()

    def __str__(self):
        return self.book_title

class bookOfTheYear(models.Model):
    BOTY_book = models.ForeignKey(book, on_delete=models.CASCADE)
    BOTY_year = models.IntegerField(unique=True)

    def __str__(self):
        return f"{self.BOTY_year} - {self.BOTY_book}"
    
    @property
    def author(self):
        return self.BOTY_book.book_writer
