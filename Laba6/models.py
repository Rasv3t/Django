from django.db import models

class Department(models.Model):

    name = models.CharField(max_length=50)
    manager = models.CharField(max_length=50)
    floor = models.IntegerField()
    budget = models.FloatField()

    def __str__(self):
        return self.name

class Employee(models.Model):

    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    position = models.CharField(max_length=50)
    salary = models.FloatField()

    def __str__(self):
        return f'{self.first_name} {self.last_name}'
