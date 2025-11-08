from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def index(request):
    # return HttpResponse("Bienvenido al Sistema escolar")
    return render(request, "appse/index.html")

def acercade(request):
    return render(request, "appse/acercade.html")

def misionvision(request):
    return render(request, "appse/misionvision.html")

def contactanos(request):
    return render(request, "appse/contactanos.html")

def iniciarsesion(request):
    return render(request, "appse/iniciarsesion.html")
