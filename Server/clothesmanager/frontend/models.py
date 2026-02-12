from django.db import models

class Category(models.Model):
    name = models.CharField(max_length=50)
    def __str__(self):
        return self.name


# Create your models here.
class Item(models.Model):
    name = models.CharField(max_length=100)
    category = models.ForeignKey(Category, null=True, blank=True, on_delete=models.SET_NULL)
    purchase_date = models.DateField()
    purchase_price_cents = models.IntegerField() 


    def __str__(self):
        return self.name

class Wear(models.Model):
    item = models.ForeignKey(Item, on_delete=models.CASCADE)
    datetime = models.DateTimeField(auto_now_add=True, null=True)

    def __str__(self):
        return f"{self.item.name} - {self.datetime}"
