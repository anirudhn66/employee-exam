from django.db import models

# Create your models here.

class Employee(models.Model):
    
    name = models.CharField(max_length=100)

    employee_id = models.CharField(max_length=20, unique=True)

    department = models.CharField(max_length=50)

    designation = models.CharField(max_length=50)

    salary = models.DecimalField(max_digits=10, decimal_places=2)