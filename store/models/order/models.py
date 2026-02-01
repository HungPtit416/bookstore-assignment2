from django.db import models
from store.models.customer.models import Customer
from store.models.book.models import Book

class Cart(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    is_active = models.BooleanField(default=True)

class CartItem(models.Model):
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.IntegerField()

class Order(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    total_price = models.FloatField()
    status = models.CharField(max_length=50)

class Payment(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    method_name = models.CharField(max_length=50)
    status = models.CharField(max_length=50)

class Shipping(models.Model):
    order = models.OneToOneField(Order, on_delete=models.CASCADE)
    method_name = models.CharField(max_length=50)
    fee = models.FloatField()
