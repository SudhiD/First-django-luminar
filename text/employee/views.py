from django.shortcuts import render
from django.views import View
from .models import Employee
from .forms import EmployeeForm

# Create your views here.

class AddEmployee(View):
    def get(self,request):
        form = EmployeeForm()
        return render(request,'addemployee.html',{'form':form})
    
    def post(self,request):
        form = EmployeeForm(request.POST,request.FILES)
        if form.is_valid():
            form.save()
            return render(request,'addemployee.html',{'form':form})   

class ViewEmployee(View):
    def get(self,request):
        data = Employee.objects.all()
        return render(request,'viewemployee.html',{'employees':data})         


