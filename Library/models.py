from django.db import models

# Create your models here.

class Book(models.Model):
    Book_name = models.CharField()
    Book_colour = models.CharField()
    Book_pages = models.IntegerField()
    Year_of_Publication = models.IntegerField()
     
    def __str__(self):
        return self.Book_name

class Author(models.Model):
    Book_name = models.ForeignKey(Book, on_delete = models.CASCADE)
    author_name = models.CharField()
    author_age = models.IntegerField

    def __str__(self):
        return self.author_name

