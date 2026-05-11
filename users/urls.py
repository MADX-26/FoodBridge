from django.urls import path
from .views import *


urlpatterns = [

    path('signup/', signup_view, name='signup'),
    path('login/', login_view, name='login'),
    path('dashboard/', dashboard_view, name='dashboard'),
    
    path(
    'restaurant-dashboard/',
    restaurant_dashboard,
    name='restaurant_dashboard'
    ),

    path(
        'customer-dashboard/',
        customer_dashboard,
        name='customer_dashboard'
    ),

    path(
        'ngo-dashboard/',
        ngo_dashboard,
        name='ngo_dashboard'
    ),

]