from django.contrib import admin

# Register your models here.

from .models import Employee

@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'name',
        'email',
        'department',
        'salary',
        'status',
    )

    list_filter = (
        'status',
        'department',
    )

    search_fields = (
        'name',
        'email',
        'department',
    )

    ordering = (
        '-id',
    )

    list_editable = (
        'status',
    )

    readonly_fields = (
        'id',
    )

    fieldsets = (
        ('Basic Information', {
            'fields': ('id', 'name', 'email')
        }),
        ('Work Details', {
            'fields': ('department', 'salary')
        }),
        ('Status', {
            'fields': ('status',)
        }),
    )
