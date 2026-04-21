from django.db import models

# Create your models here.
class Employee(models.Model):
    E_name=models.CharField(max_length=300)
    E_salary=models.IntegerField()
    E_age=models.IntegerField()
    E_email=models.EmailField()