from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login as auth_login
from django.contrib.auth.models import User
from django.contrib.auth import logout
from .models import Order

def home(request):
    orders = []

    if request.user.is_authenticated:
        orders = Order.objects.filter(
            user=request.user
        ).order_by('-order_date')

    return render(request, 'store/home.html', {
        'orders': orders
    })

def login(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            auth_login(request, user)
            return redirect('/')

        return render(request, 'store/login.html',
                      {'error': 'Invalid email or password!'})

    return render(request, 'store/login.html')

def signup(request):
    if request.method == "POST":
        full_name = request.POST.get("full_name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            return render(request, 'store/signup.html',
                          {'error': 'Passwords do not match!'})

        if User.objects.filter(username=email).exists():
            return render(request, 'store/signup.html',
                          {'error': 'Email already registered!'})

        User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=full_name
        )

        return redirect('/login/')

    return render(request, 'store/signup.html')
def profile(request):
    if not request.user.is_authenticated:
        return redirect('/login/')

    return render(request, 'store/profile.html')
def user_logout(request):
    logout(request)
    return redirect('/login/')

def checkout(request):
    if not request.user.is_authenticated:
        return redirect('/login/')

    if request.method == "POST":
        items = request.POST.get("items")
        total = request.POST.get("total")
        customer_name = request.POST.get("customer_name")
        address = request.POST.get("address")
        phone = request.POST.get("phone")

        if not items or not total:
            return redirect('/')

        Order.objects.create(
            user=request.user,
            items=items,
            total=total,
            customer_name=customer_name,
            address=address,
            phone=phone
        )

        return redirect('/')

    return redirect('/')
