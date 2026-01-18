


from django.urls import path
from .views import (
    employee_list,
    employee_detail,
    employee_list_page,
    add_employee_page,
    delete_employee,inactive_employee_list_page,employee_detail_page, edit_employee_page
)

urlpatterns = [
    # API
    path('employees/', employee_list),
    path('employees/<int:pk>/', employee_detail),

    # Frontend
    path('employees-ui/', employee_list_page, name='employee_list_page'),
    path('employees-ui/add/', add_employee_page, name='add_employee'),
    path('employees-ui/delete/<int:pk>/', delete_employee, name='delete_employee'),
     path('employees-ui/inactive/',inactive_employee_list_page, name='inactive_employee_list'),
     path(
    'employees-ui/<int:pk>/',
    employee_detail_page,
    name='employee_detail_page'
),
path(
    'employees-ui/edit/<int:pk>/',
    edit_employee_page,
    name='edit_employee'
),
]
