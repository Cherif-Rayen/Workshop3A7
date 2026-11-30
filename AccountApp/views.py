from django.shortcuts import render
from django.http import HttpResponse,Http404
from django.urls import reverse_lazy
from .models import Doctor
from django.views.generic import ListView,CreateView
# Create your views here.
def home(req,name):
    return HttpResponse(f"Hello {name}")
'''
def listDoctor(request):
    liste=Doctor.objects.all()
    return render(request, 'accounts/liste.html', {
        'doctors' : liste
    })
'''
class ListDoctorView(ListView):
    model=Doctor
    template_name='accounts/liste.html'
    context_object_name='doctors'

class AddDoctorView(CreateView):
    model=Doctor
    template_name='accounts/form.html'
    fields= '__all__'
    success_url= reverse_lazy('listedoctors')
def detailDoctor(req,id):
    try:
        doctor=Doctor.objects.get(pk=id)
        liste_app=doctor.appointements.all()
    except Doctor.DoesNotExist:
        raise Http404("Doctor not found")
    return render(req,'accounts/detail_doctor.html', {
        'doc':doctor,'liste':liste_app
    })