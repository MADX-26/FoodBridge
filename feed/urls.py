from django.urls import path

from .views import *


urlpatterns = [

    path('feed/', food_feed, name='food_feed'),
    path('', home, name='home'),
    path(

    'support/<int:restaurant_id>/',

    support_restaurant,

    name='support_restaurant'
    ),
    path(

    'restaurant/<int:restaurant_id>/',

    restaurant_profile,

    name='restaurant_profile'
),
    path(

    'notifications/',

    notifications,

    name='notifications'
),
]