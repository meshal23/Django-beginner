from django.shortcuts import render
from django.http import HttpResponse
from .models import Tour

# Create your views here.
def index(request):
    tours = Tour.objects.all() # fetch all tours data inside the database
    context = {"tours":tours}

    return render(request, "tours/index.html", context)
