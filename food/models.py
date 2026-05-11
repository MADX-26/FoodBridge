from django.db import models
from users.models import CustomUser


class FoodItem(models.Model):

    FOOD_TYPES = (
        ('free', 'Free'),
        ('discount', 'Discount'),
    )

    restaurant = models.ForeignKey(
        CustomUser,
        on_delete=models.CASCADE
    )

    food_name = models.CharField(max_length=200)

    quantity = models.IntegerField()

    expiry_time = models.DateTimeField()

    food_type = models.CharField(
        max_length=20,
        choices=FOOD_TYPES
    )

    price = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):

        return self.food_name

class FoodClaim(models.Model):
    
    STATUS_CHOICES = (

        ('pending', 'Pending'),

        ('approved', 'Approved'),

        ('collected', 'Collected'),

        ('cancelled', 'Cancelled'),

    )

    food = models.ForeignKey(

        FoodItem,

        on_delete=models.CASCADE
    )

    user = models.ForeignKey(

        CustomUser,

        on_delete=models.CASCADE
    )

    status = models.CharField(

        max_length=20,

        choices=STATUS_CHOICES,

        default='pending'
    )

    claimed_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return f"{self.user.username} claimed {self.food.food_name}"

