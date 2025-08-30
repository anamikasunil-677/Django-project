from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)  # unique so no duplicate categories

    def __str__(self):
        return self.name


class Product(models.Model):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)  # allow optional description
    price = models.DecimalField(max_digits=10, decimal_places=2)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="products") 
    stock = models.PositiveIntegerField(default=0)  # ensures stock is never negative
    image = models.ImageField(upload_to="products/", blank=True, null=True)

    def __str__(self):
        return self.name
