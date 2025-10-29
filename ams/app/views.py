from django.shortcuts import render, redirect,get_object_or_404
from .models import Pressure
from .forms import PressureForm

def home(request):
    return render(request,'index.html')

def showtransducer(request):
    return render(request,'transducer.html')

def showtransmitter(request):
    return render(request,'transmitter.html')

def createpressure(request):
    if request.method == 'POST':
        form = PressureForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('pressurelist')  
    else:
        form = PressureForm()
    return render(request, 'pressureform.html', {'form': form})


def pressurelist(request):
    pressures = Pressure.objects.all()
    return render(request, 'pressurelist.html', {'pressures': pressures})


def updatepressure(request, pk):
    pressure = get_object_or_404(Pressure, pk=pk)
    if request.method == 'POST':
        form = PressureForm(request.POST, instance=pressure)
        if form.is_valid():
            form.save()
            return redirect('pressurelist')
    else:
        form = PressureForm(instance=pressure)
    return render(request, 'pressureform.html', {'form': form})

def deletepressure(request, pk):
    pressure = get_object_or_404(Pressure, pk=pk)
    if request.method == 'POST':
        pressure.delete()
    return redirect('pressurelist')



def text(request):
    return redirect('pressurelist')