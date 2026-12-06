from django.db import models
from django.contrib.auth.models import User


class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    items = models.TextField()
    total = models.DecimalField(max_digits=10, decimal_places=2)
    order_date = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=50, default="Order Placed")
    customer_name = models.CharField(max_length=100, default="Unknown")
    address = models.TextField(default="Not provided")
    phone = models.CharField(max_length=15, default="0000000000")

    def __str__(self):
       return f"Order {self.id} - {self.user.username}"

# Create your models here.
