from django.db import models

# Create your models here.

class Customer(models.Model):
    name = models.CharField(max_length=100)
    address = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Orders(models.Model):
    customer_name = models.ForeignKey(Customer,on_delete=models.CASCADE)
    item = models.CharField(max_length=100)
    quantity = models.IntegerField(default=0)
    def __str__(self):
        return f"{self.customer_name} {self.item} {self.quantity}"
