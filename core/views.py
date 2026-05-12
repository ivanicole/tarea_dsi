from django.shortcuts import render
from portafolio.models import Portafolio

def portada(request):
    return render(request, "core/portada.html")

def about(request):
    return render(request, "core/about.html")

def portafolio(request):
    datos = Portafolio.objects.all()
    return render(request, "core/portafolio.html", {
        'portafolios': datos
    })

def contacto(request):
    return render(request, "core/contacto.html")