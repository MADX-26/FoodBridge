from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth import login
from django.http import HttpResponse
from food.models import FoodItem, FoodClaim
from .forms import CustomUserCreationForm


def signup_view(request):

    if request.method == 'POST':

        form = CustomUserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('login')

        else:

            form = CustomUserCreationForm()

    return render(request, 'users/signup.html', {'form': form})


def login_view(request):

    if request.method == 'POST':

        form = AuthenticationForm(data=request.POST)

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            if user.user_type == 'restaurant':

                return redirect('restaurant_dashboard')

            elif user.user_type == 'customer':

                return redirect('customer_dashboard')

            elif user.user_type == 'ngo':

                return redirect('ngo_dashboard')

    else:

        form = AuthenticationForm()

    return render(request, 'users/login.html', {'form': form})


def dashboard_view(request):

    return HttpResponse("Welcome to Dashboard")


def restaurant_dashboard(request):
    
    total_foods = FoodItem.objects.filter(

        restaurant=request.user

    ).count()

    pending_claims = FoodClaim.objects.filter(

        food__restaurant=request.user,

        status='pending'

    ).count()

    recent_foods = FoodItem.objects.filter(

        restaurant=request.user

    ).order_by('-created_at')[:5]

    return render(

        request,

        'users/restaurant_dashboard.html',

        {

            'total_foods': total_foods,

            'pending_claims': pending_claims,

            'recent_foods': recent_foods,
        }
    )


def customer_dashboard(request):
    
    return render(

        request,

        'users/customer_dashboard.html'
    )


def ngo_dashboard(request):

    return HttpResponse("Welcome NGO")