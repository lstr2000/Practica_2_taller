from django.shortcuts import render

def index(request):
    return render(request,'index.html')

def servicios(request):
    return render(request,'servicios.html')

def sesiones(request):
    return render(request,'sesiones.html')