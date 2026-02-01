from django.db import models

class Category(models.Model):
    type = models.CharField(max_length=100)

    def __str__(self):
        return self.type


class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    price = models.FloatField()
    stock_quantity = models.IntegerField()
    category = models.ForeignKey(Category, on_delete=models.CASCADE)

    def __str__(self):
        return self.title


class Rating(models.Model):
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    customer_id = models.IntegerField()
    score = models.FloatField()
