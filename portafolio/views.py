from django.shortcuts import render
from .models import Portafolio

def portafolio(request):
    datos = Portafolio.objects.all()
    return render(request, 'core/portafolio.html', {
        'portafolios': datos
    })
