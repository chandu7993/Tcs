from django.shortcuts import render

# Create your views here.
def index_view(request):
    return render(request,'testapp/index.html')
from testapp.models import Employee
def user_list(request):
    emp_rec=Employee.objects.all()
    return render(request,'testapp/list.html',{'emp_rec':emp_rec})

from testapp.forms import EmployeeForm
def user_add(request):
    form=EmployeeForm()
    if request.method == 'POST':
        form=EmployeeForm(request.POST)
        if form.is_valid():
            form.save(commit=True)
        return index_view(request)
    return render(request,'testapp/user.html',{'form':form})