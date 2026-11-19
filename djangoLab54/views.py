from django.shortcuts import render
from .models import Department, Employee

general_info = {
    'title': 'KIRILL CORPORATION'
}

def index(request):
    departments = Department.objects.all()
    return render(request, 'first_table.html', context)