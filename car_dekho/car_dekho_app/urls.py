from django.urls import path

from car_dekho_app.views import car_list, car_detail
 

urlpatterns = [
    path('cars/', car_list, name='car_list'),
    path ('<int:id>/', car_detail, name = 'car_detail'),
]