from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

class Food(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to="images/", blank=True, null=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.SET_NULL,
        related_name="foods"
        ,null=True, blank=True)
    price = models.DecimalField(max_digits=15, decimal_places=3)
    is_active = models.BooleanField(default=False) 
    added_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class Table(models.Model):
    table_number = models.PositiveIntegerField()
    is_active = models.BooleanField(default=True)
    date= models.DateTimeField(auto_now_add=True)


class Order_food(models.Model):
    created_by = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="customer")
    total_price = models.DecimalField(max_digits=25, decimal_places=2)

    def __str__(self):
        return self.created_by.username
    
class Order_food_item(models.Model):
    order_food= models.ForeignKey(Order_food, on_delete=models.CASCADE, related_name="food_items")
    food = models.ForeignKey(
        Food,
        on_delete=models.CASCADE,
        related_name="order_food_items",)
    price = models.DecimalField(max_digits=17, decimal_places=2)
    quantity = models.PositiveIntegerField(default=1)
    total_sum = models.DecimalField(max_digits=17, decimal_places=2)

    def __str__(self):
        return f"{self.order} item"
    
    class Meta:
        ordering = ["order_food",]

class Order_table(models.Model):
    table_number = models.ForeignKey(Table,on_delete=models.CASCADE, related_name="ordered_table")
    created_by = models.ForeignKey(
        User, 
        on_delete=models.CASCADE,
        related_name="table_orders")
    date = models.DateTimeField()

    def __str__(self):
        return self.created_by
    
    class Meta:
        ordering = ["-date",]


