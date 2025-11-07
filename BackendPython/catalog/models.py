from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=150)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.IntegerField(default=0)

    front = models.ImageField(upload_to="products/", null=True, blank=True)
    back = models.ImageField(upload_to="products/", null=True, blank=True)

    def __str__(self):
        return f"{self.name} (${self.price})"