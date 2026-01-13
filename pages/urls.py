from django.urls import path
from .views import home, cars_list, register, profile, entry, profile_update, booking, car_details, contact
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', home,  name="home_page"),
    path('cars_list/',cars_list ,name = "cars"),
    path('register/', register, name = "register"),
    path('login/', auth_views.LoginView.as_view(template_name = 'pages/login.html'), name= 'login'),
    path('profile/', profile, name= "profile"),
    path('entry/', entry, name = "entry"),
    path('update_profile/', profile_update, name="profile_update"),
    path('booking/<int:car_id>/', booking, name="booking"),
    path('logout/', auth_views.LogoutView.as_view(next_page='home_page'), name='logout'),
    path('car_details/<int:car_id>/', car_details, name = "car_details"),
    path('contact_us/',contact, name='contact' )
]
