from django.db import models

# Create your models here.

class Book(models.Model):
    title = models.CharField(max_length=80)
    author  = models.CharField(max_length=80)
    description  = models.TextField()
    price = models.DecimalField(decimal_places=2, max_digits=5)
    stock_count = models.IntegerField()
    published_date = models.DateField()
    is_available = models.BooleanField()

    def __str__(self):
        return f"{self.title} {self.author}"
