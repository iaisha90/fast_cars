from django.db import models
from django.contrib.auth.models import User

# Create your models here.

# model for uploading cars by super user
class Car(models.Model):
    name = models.CharField(max_length=50)
    category = models.CharField(max_length=20)
    description = models.CharField(max_length=250)
    availability = models.BooleanField()
    image = models.ImageField()
    
    def __str__(self):
        return self.name

# client information model + user model adopted from djano user model
class Client (models.Model):

    # combinind user model with client model
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='client_profile')

    age = models.IntegerField()
    phone = models.CharField(max_length=14)
    address = models.CharField(max_length=100)
    state = models.CharField(max_length=15)
    city = models.CharField(max_length=15)
    password = models.CharField(max_length=12)


    def __str__(self):
        return self.user.username
    
# booking model
class Booking(models.Model):
    LOCATIONS = [
        ("T", "Tarauni"),
        ("Z", "Zoo road"),
        ("S", "Sabon Gari"),
    ]

    user = models.ForeignKey(Client, on_delete=models.CASCADE, related_name='bookings')
    car = models.ForeignKey(Car, on_delete=models.CASCADE, related_name='bookings')

    pick_up_date = models.DateField()
    drop_off_date = models.DateField()
    pick_up_location = models.CharField(max_length=1, choices=LOCATIONS)
    drop_off_location = models.CharField(max_length=1, choices=LOCATIONS)

    def __str__(self):
        return f"{self.user.email} - {self.car.name}"





