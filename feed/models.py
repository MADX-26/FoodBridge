from django.db import models

from users.models import CustomUser


class RestaurantSupport(models.Model):

    restaurant = models.ForeignKey(

        CustomUser,

        on_delete=models.CASCADE,

        related_name='supports_received'
    )

    user = models.ForeignKey(

        CustomUser,

        on_delete=models.CASCADE,

        related_name='supports_given'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return f"{self.user.username} supported {self.restaurant.username}"
    
class Notification(models.Model):
    
    user = models.ForeignKey(

        CustomUser,

        on_delete=models.CASCADE
    )

    message = models.TextField()

    is_read = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return f"Notification for {self.user.username}"