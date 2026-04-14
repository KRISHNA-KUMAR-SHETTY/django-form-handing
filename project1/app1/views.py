from django.shortcuts import render,redirect
from django.http import HttpResponse

from .models import Car
from .forms import carform,Update


# Create your views here.


def addcar(request):
    if request.method=='POST':
        fm= carform(request.POST)
        if fm.is_valid():
             id=fm.cleaned_data['id']
             cname=fm.cleaned_data['cname']
             company=fm.cleaned_data['company']
             transmission=fm.cleaned_data['transmission']
             fueltype=fm.cleaned_data['fueltype']
             price=fm.cleaned_data['price']
             save_car= Car.objects.create(id=id,cname=cname,company=company,transmission=transmission,fueltype=fueltype,price=price)
             return redirect('showcars')
        
        context={
            'addform':fm
        }
        return render(request,'addcar.html',context)
    
    context={
            'addform':carform()
        }
    return render(request,'addcar.html',context)
    

def showcars(request):
    context= {
        "form":Car.objects.all()
    }
    return render(request,'showcars.html',context)

def updatecar(request,cid):
    try:
        m = Car.objects.get(id=cid)

    except:
        return HttpResponse("Car not found")
    Car_qs= Car.objects.filter(id=cid)
    save_car=Car_qs[0]
    Car_dict=Car_qs.values()[0]
    if request.method=='POST':
        fm= Update(request.POST)
        if fm.is_valid():
            save_car.id=fm.cleaned_data['id']
            save_car.cname=fm.cleaned_data['cname']
            save_car.company=fm.cleaned_data['company']
            save_car.transmission=fm.cleaned_data['transmission']
            save_car.fueltype=fm.cleaned_data['fueltype']
            save_car.price=fm.cleaned_data['price']
            save_car.save()
            return redirect('showcars')
        context={
            'updateform':fm
        }
        return render(request,'updatecar.html',context)
    
    context={
            'updateform':Update(data=Car_dict)
        }
    return render(request,'updatecar.html',context)

            
def delete(request,cid):
    try:
        delete_car=Car.objects.get(id=cid)

    except:
        return HttpResponse("Invalid Car")
    
    if request.method=='POST':
        delete_car.delete()
        return redirect("showcars")
    
    context={
        "form": delete_car
    }
    return render(request,'deletecar.html',context)


    