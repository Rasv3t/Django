from django.shortcuts import render
from .models import Department, Employee

general_info = {
    'title': 'KIRILL CORPORATION'
}


def index(request):
    return render(request, 'laba6/index.html', general_info)


def departments(request):
    context = {
        **general_info,
        'departments': Department.objects.all(),
    }
    return render(request, 'laba6/departments.html', context)


def employees(request):
    context = {
        **general_info,
        'employees': Employee.objects.select_related('department'),
    }
    return render(request, 'laba6/employees.html', context)
