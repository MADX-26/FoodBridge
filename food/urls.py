from django.urls import path
from .views import *


urlpatterns = [

    path('add-food/', add_food, name='add_food'),
    path(

        'claim-food/<int:food_id>/',

        claim_food,

        name='claim_food'
    ),
    path(

        'approve-claim/<int:claim_id>/',

        approve_claim,

        name='approve_claim'
    ),
    path(

        'predict-food/',

        predict_food_waste,

        name='predict_food'
    ),
    path(

        'restaurant-claims/',

        restaurant_claims,

        name='restaurant_claims'
        ),

    path(

        'approve-claim/<int:claim_id>/',

        approve_claim,

        name='approve_claim'
    ),

    path(

        'reject-claim/<int:claim_id>/',

        reject_claim,

        name='reject_claim'
    ),
    path(

        'my-claims/',

        my_claims,

        name='my_claims'
    ),

]