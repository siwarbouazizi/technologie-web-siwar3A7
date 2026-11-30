from django.http import HttpResponse
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from AccountApp.models import Doctor
from django.shortcuts import render

# Create your views here.

def home(request, name):
    return HttpResponse(f"*****Welcome {name}!!******")


def listDoctors(request):
    liste = Doctor.objects.all()
    return render(request, 'accounts/liste.html', {'doctors': liste})


def detailDoctor(request, id):
    try:
        doctor = Doctor.objects.get(id=id)
        liste_app = doctor.appointments.all()

    except Doctor.DoesNotExist:
        return HttpResponse("Doctor not found")

    return render(request, 'accounts/detail_doctor.html', {'doctor': doctor, 'liste': liste_app})


class ListDoctorsView(ListView):
    model = Doctor
    template_name = 'accounts/liste.html'
    context_object_name = 'doctors'


class AddDoctorView(CreateView):
    model = Doctor
    template_name = 'accounts/form.html'
    fields = '__all__'
    success_url = reverse_lazy('listDoctors')