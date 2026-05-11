from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *
from .forms import FoodItemForm
from feed.models import Notification



def add_food(request):

    if request.user.user_type != 'restaurant':

        return HttpResponse(
            "Only restaurants can add food."
        )

    if request.method == 'POST':

        form = FoodItemForm(request.POST)

        if form.is_valid():

            food = form.save(commit=False)

            food.restaurant = request.user

            food.save()

            return redirect('restaurant_dashboard')

    else:

        form = FoodItemForm()

    return render(
        request,
        'food/add_food.html',
        {'form': form}
    )
    
def claim_food(request, food_id):
    
    if request.user.is_superuser:

        return HttpResponse(
            "Admins cannot claim food."
        )

    if request.user.user_type == 'restaurant':

        return HttpResponse(
            "Restaurants cannot claim food."
        )

    food = FoodItem.objects.get(id=food_id)

    already_claimed = FoodClaim.objects.filter(

        food=food,

        user=request.user

    ).exists()

    if already_claimed:

        return HttpResponse(
            "You already claimed this food."
        )

    FoodClaim.objects.create(

        food=food,

        user=request.user
    )

    return redirect('food_feed')

def approve_claim(request, claim_id):
    
    claim = FoodClaim.objects.get(
        id=claim_id
    )

    if claim.food.restaurant != request.user:

        return HttpResponse(
            "Unauthorized access."
        )

    claim.status = 'approved'

    claim.save()

    Notification.objects.create(

        user=claim.user,

        message=(
            f"Your claim for "
            f"{claim.food.food_name} "
            f"was approved."
        )
    )
    print("Notification created")

    return redirect('restaurant_claims')

def predict_food_waste(request):
    
    prediction = None

    if request.method == 'POST':

        customers = int(
            request.POST.get('customers')
        )

        meals_prepared = int(
            request.POST.get('meals_prepared')
        )

        estimated_leftover = (
            meals_prepared - customers
        )

        if estimated_leftover < 0:

            estimated_leftover = 0

        prediction = estimated_leftover

    return render(

        request,

        'food/predict.html',

        {'prediction': prediction}
    )

def restaurant_claims(request):
    
    if request.user.user_type != 'restaurant':

        return HttpResponse(
            "Only restaurants can access this page."
        )

    claims = FoodClaim.objects.filter(

        food__restaurant=request.user

    ).order_by('-claimed_at')

    return render(

        request,

        'food/restaurant_claims.html',

        {'claims': claims}
    )

from feed.models import Notification


def approve_claim(request, claim_id):

    claim = FoodClaim.objects.get(
        id=claim_id
    )

    if claim.food.restaurant != request.user:

        return HttpResponse(
            "Unauthorized access."
        )

    claim.status = 'approved'

    claim.save()

    Notification.objects.create(

        user=claim.user,

        message=(
            f"Your claim for "
            f"{claim.food.food_name} "
            f" was approved."
        )
    )

    return redirect('restaurant_claims')

def reject_claim(request, claim_id):
    
    claim = FoodClaim.objects.get(
        id=claim_id
    )

    if claim.food.restaurant != request.user:

        return HttpResponse(
            "Unauthorized access."
        )

    claim.status = 'cancelled'

    claim.save()

    return redirect('restaurant_claims')

def my_claims(request):
    
    claims = FoodClaim.objects.filter(

        user=request.user

    ).order_by('-claimed_at')

    return render(

        request,

        'food/my_claims.html',

        {'claims': claims}
    )