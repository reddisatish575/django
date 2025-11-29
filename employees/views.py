from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, get_object_or_404, render

from employees.models import Employee

# Create your views here.
def employee_detail(request, pk):
    # Logic to retrieve employee details by primary key (pk)
    # try:
    #     employee = Employee.objects.get(pk=pk)
    #     print("Employee:", employee)
    # except:
    #     raise Http404("Employee does not exist")
    employee = get_object_or_404(Employee, pk=pk)
    print("Employee:", employee)
    context = {
        'employee': employee
    }
    # return HttpResponse(f"Employee Detail Page for Employee ID: {employee}")
    return render(request, 'employee_detail.html', context)