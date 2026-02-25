from django.shortcuts import render,redirect
from . models import *
def home(request):
    return render(request,'index.html')

def view_page(request):
    student = Students.objects.all()
    return render(request,'view_details.html',{'std':student})

def add_page(request):
    if request.method == "POST":
        name = request.POST.get("name")
        age = request.POST.get("age")
        dept = request.POST.get("dept")
        grade = request.POST.get("grade") or 'A'
        phone = request.POST.get("phone") or '0000000000'
        Students.objects.create(name=name, age=age, dept=dept, grade=grade, phone=phone)
        return redirect("viewurl")
    return render(request,'add_details.html')