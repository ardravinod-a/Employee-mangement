from django.shortcuts import render,redirect

# Create your views here.
from django.http import HttpResponse
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
import json

from .models import Employee
@csrf_exempt
def employee_list(request):

    if request.method == 'GET':
        employees = Employee.objects.filter(status='ACTIVE')
        data = []

        for emp in employees:
            data.append({
                "id": emp.id,
                "name": emp.name,
                "email": emp.email,
                "department": emp.department,
                "salary": float(emp.salary),
                "status": emp.status
            })

        return HttpResponse(
            json.dumps(data),
            content_type="application/json",
            status=200
        )

    elif request.method == 'POST':
        body = json.loads(request.body)

        if Employee.objects.filter(email=body['email']).exists():
            return HttpResponse(
                json.dumps({"error": "Email already exists"}),
                content_type="application/json",
                status=400
            )

        emp = Employee.objects.create(
            name=body['name'],
            email=body['email'],
            department=body['department'],
            salary=body['salary'],
            status='ACTIVE'
        )

        return HttpResponse(
            json.dumps({"message": "Employee created", "id": emp.id}),
            content_type="application/json",
            status=201
        )
@csrf_exempt
def employee_detail(request, pk):

    emp = get_object_or_404(Employee, pk=pk)

    if request.method == 'GET':
        data = {
            "id": emp.id,
            "name": emp.name,
            "email": emp.email,
            "department": emp.department,
            "salary": float(emp.salary),
            "status": emp.status
        }

        return HttpResponse(
            json.dumps(data),
            content_type="application/json",
            status=200
        )

    elif request.method == 'PUT':
        body = json.loads(request.body)

        emp.name = body.get('name', emp.name)
        emp.department = body.get('department', emp.department)
        emp.salary = body.get('salary', emp.salary)

        if 'email' in body and body['email'] != emp.email:
            if Employee.objects.filter(email=body['email']).exists():
                return HttpResponse(
                    json.dumps({"error": "Email already exists"}),
                    content_type="application/json",
                    status=400
                )
            emp.email = body['email']

        emp.save()

        return HttpResponse(
            json.dumps({"message": "Employee updated"}),
            content_type="application/json",
            status=200
        )

    elif request.method == 'DELETE':
        emp.status = 'INACTIVE'
        emp.save()

        return HttpResponse(
            json.dumps({"message": "Employee marked as INACTIVE"}),
            content_type="application/json",
            status=204
        )
def employee_list_page(request):
    employees = Employee.objects.filter(status='ACTIVE')
    return render(request, 'employees/list.html', {'employees': employees})
def add_employee_page(request):

    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        department = request.POST['department']
        salary = request.POST['salary']

        if Employee.objects.filter(email=email).exists():
            return HttpResponse("Email already exists")

        Employee.objects.create(
            name=name,
            email=email,
            department=department,
            salary=salary,
            status='ACTIVE'
        )

        return redirect('employee_list_page')

    return render(request, 'employees/add.html')
def delete_employee(request, pk):
    emp = get_object_or_404(Employee, pk=pk)
    emp.status = 'INACTIVE'
    emp.save()
    return redirect('employee_list_page')
def inactive_employee_list_page(request):
    employees = Employee.objects.filter(status='INACTIVE')
    return render(request, 'employees/inactive_list.html', {
        'employees': employees
    })
def employee_detail_page(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, 'employees/detail.html', {
        'employee': employee
    })
def edit_employee_page(request, pk):
    emp = get_object_or_404(Employee, pk=pk)

    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        department = request.POST['department']
        salary = request.POST['salary']

        # Unique email check (exclude current employee)
        if Employee.objects.filter(email=email).exclude(pk=pk).exists():
            return HttpResponse("Email already exists")

        emp.name = name
        emp.email = email
        emp.department = department
        emp.salary = salary
        emp.save()

        return redirect('employee_list_page')

    return render(request, 'employees/edit.html', {'emp': emp})
