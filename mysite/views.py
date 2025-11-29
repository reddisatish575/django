

from django.http import HttpResponse
from django.shortcuts import render

from employees.models import Employee


def home(request):
    # return HttpResponse("Welcome to the Home Page!")
    employees = Employee.objects.all()
    context = {
        'employees': employees
    }
    print("Employees:", employees)
    return render(request, 'home.html', context)

