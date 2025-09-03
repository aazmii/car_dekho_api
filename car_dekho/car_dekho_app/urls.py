from django.urls import path

from car_dekho_app.views import ShowroomView, ShworoomDetail, car_list, car_detail
 

urlpatterns = [
    path('cars/', car_list, name='car_list'),
    path ('car/<int:id>/', car_detail, name = 'car_detail'),
    path('showrooms/',  ShowroomView.as_view(), name='showroom_list'),
    path('showroom/<int:id>', ShworoomDetail.as_view(),name='sowroom_details')
]