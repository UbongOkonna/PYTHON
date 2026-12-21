from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):
        return self.name

class Shoe(models.Model):
    name = models.CharField(max_length=150)
    brand = models.CharField(max_length=100)
    category = models.ForeignKey(
        Category,
        on_delete=models.PROTECT,
        related_name='shoes'
    )
    price = models.DecimalField(max_digits=10, decimal_places=2)
    is_availabale = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.brand} . {self.name}"


class ShoeVariant(models.Model):
    shoe = models.ForeignKey(
        Shoe,
        on_delete=models.CASCADE,
        related_name="variants",
    ) 
    size = models.CharField(max_length=10)
    color = models.CharField(max_length=50)
    stock = models.PositiveIntegerField(default=0)


    class Meta:
        unique_together = ("shoe", "size", "color")

    def __str__(self):
        return f"{self.shoe.name} | size {self.size} | {self.color} (stock: {self.stock})" 
    
