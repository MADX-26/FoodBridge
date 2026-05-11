from django.shortcuts import redirect, render
from django.db.models import Count
from food.models import FoodItem
from users.models import CustomUser
from .models import RestaurantSupport, Notification

def food_feed(request):

    foods = FoodItem.objects.all().order_by('-created_at')

    return render(
        request,
        'feed/feed.html',
        {'foods': foods}
    )

def home(request):
    
    foods = FoodItem.objects.all().order_by('-created_at')[:5]

    top_restaurants = (
        CustomUser.objects
        .filter(user_type='restaurant')
        .annotate(

            total_food=Count('fooditem'),

            total_supports=Count('supports_received')
        )
        .order_by('-total_food')[:5]
    )

    total_food_items = FoodItem.objects.count()

    return render(

        request,

        'feed/home.html',

        {
            'foods': foods,

            'top_restaurants': top_restaurants,

            'total_food_items': total_food_items,
        }
    )

def support_restaurant(request, restaurant_id):
    
    restaurant = CustomUser.objects.get(
        id=restaurant_id
    )

    already_supported = (
        RestaurantSupport.objects.filter(

            restaurant=restaurant,

            user=request.user

        ).exists()
    )

    if not already_supported:

        RestaurantSupport.objects.create(

            restaurant=restaurant,

            user=request.user
        )

    return redirect('home')

def restaurant_profile(request, restaurant_id):
    
    restaurant = CustomUser.objects.get(
        id=restaurant_id
    )

    foods = FoodItem.objects.filter(
        restaurant=restaurant
    ).order_by('-created_at')

    total_supports = (
        RestaurantSupport.objects.filter(
            restaurant=restaurant
        ).count()
    )

    return render(

        request,

        'feed/restaurant_profile.html',

        {
            'restaurant': restaurant,

            'foods': foods,

            'total_supports': total_supports,
        }
    )

def notifications(request):
    
    notifications = Notification.objects.filter(

        user=request.user

    ).order_by('-created_at')

    return render(

        request,

        'feed/notifications.html',

        {'notifications': notifications}
    )