from django.urls import path
from .views import *

urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
    path('doctors/', ListDoctorsView.as_view(), name='listDoctors'),
    path('doctors/<int:id>/', detailDoctor, name='detailDoctor'),
    path('doctors/create/', AddDoctorView.as_view(), name='createDoctor'),
]