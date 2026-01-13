from django.shortcuts import render, redirect, get_object_or_404
import json
import os
from django.conf import settings
from .forms import RegistrationForm
from .forms import UserForm
from .forms import RentForm
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import Car



# Create your views here.

def home(request):
    context = {
        'title' : 'Home page'
    }
    return render(request, 'pages/home.html', context)


def cars_list(request):
    json_path = os.path.join(
        settings.BASE_DIR,'pages', 'data', 'cars.json'
    )

    with open(json_path, 'r', encoding= 'utf-8') as file:
        cars = json.load(file)

        context = {
            'title': 'list of cars',
            'cars': cars
        }
        return render(request, 'pages/cars.html', context)
    
def register(request):

    message = ""
    if request.method == "POST":
        client_form = RegistrationForm(request.POST)
        user_form = UserForm(request.POST)

        if client_form.is_valid() and user_form.is_valid():
            user = user_form.save()
            client = client_form.save(commit=False)
            client.user = user
            client.save()

            message = "Registration Successful"

            request.session["registered_email"] = user.email

            return redirect('login')

        else:
            print(user_form.errors)
            print(client_form.errors)
            message = "Please fill in the form"

    else:
        client_form = RegistrationForm()
        user_form = UserForm()
        
    context = {
        'title': 'register',
        'client': client_form,
        'user': user_form,
        'message': message
    }
    return render(request, 'pages/register.html', context)


def entry(request):
    email = request.session.get("registered_email")
    if email and User.objects.filter(email=email).exists():
        return redirect('login')

@login_required
def profile(request):
    user = request.user
    client = user.client_profile
    context = {
        'user': user,
        'client': client
    }

    return render(request, 'pages/profile.html', context)

@login_required
def profile_update(request):
    client = request.user.client_profile  

    if request.method == "POST":
        
        client.age = request.POST.get("age")
        client.phone = request.POST.get("phone")
        client.address = request.POST.get("address")
        client.state = request.POST.get("state")
        client.city = request.POST.get("city")

        client.save()   
        return redirect('profile')

    
    return render(request, 'pages/profile_update.html', {
        'client': client
    })

@login_required
def booking(request, car_id):


    car = get_object_or_404(Car, id =car_id)
    client = request.user.client_profile
    message = "please fill in the form"
    booking_form = RentForm()
    if request.method == "POST":
        booking_form = RentForm(request.POST)

        if booking_form.is_valid():
            booking = booking_form.save(commit=False)
            booking.user = client
            booking.car = car
            booking.save()

            message = "booking successful"
            return redirect('profile')

        else:
            print(booking_form.errors)

    return render(request, 'pages/rent.html', {
        'booking':booking_form,
        'message': message,
        'car': car
    })

@login_required
def car_details(request, car_id):
    car = get_object_or_404(Car, id = car_id)
    return render(request, 'pages/car_details.html', {'car': car})

def contact(request):
    context = {
        'title': 'Contact us'
    }
    return render(request, 'pages/contact.html', context)

