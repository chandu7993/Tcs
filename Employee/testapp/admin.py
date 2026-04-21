from django.contrib import admin

# Register your models here.
from testapp.models import Employee
class EmployeeAdmin(admin.ModelAdmin):
    emp_list=['E_name','E_salary','E_age','E_email']
admin.site.register(Employee,EmployeeAdmin)