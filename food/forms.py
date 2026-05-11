from django import forms
from .models import FoodItem


class FoodItemForm(forms.ModelForm):

    class Meta:

        model = FoodItem

        fields = [
            'food_name',
            'quantity',
            'expiry_time',
            'food_type',
            'price',
        ]

        widgets = {

            'expiry_time': forms.DateTimeInput(
                attrs={
                    'type': 'datetime-local'
                }
            )

        }