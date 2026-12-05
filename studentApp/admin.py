from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Student, Teacher


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display   = ['email', 'first_name', 'last_name', 'role', 'is_active', 'is_staff']
    list_filter    = ['role', 'is_active', 'is_staff']
    search_fields  = ['email', 'first_name', 'last_name']
    ordering       = ['email']

    fieldsets = (
        (None,           {'fields': ('email', 'password')}),
        ('Personal info', {'fields': ('first_name', 'last_name', 'role')}),
        ('Permissions',   {'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')}),
        ('Timestamps',    {'fields': ('created_at', 'updated_at')}),
    )
    add_fieldsets = (
        (None, {
            'classes': ('wide',),
            'fields': ('email', 'first_name', 'last_name', 'role', 'password1', 'password2'),
        }),
    )
    readonly_fields = ['created_at', 'updated_at']


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display  = ['user', 'phone', 'enrollment_date', 'created_at']
    search_fields = ['user__email', 'user__first_name', 'user__last_name']
    readonly_fields = ['enrollment_date', 'created_at', 'updated_at']


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display  = ['user', 'subject', 'phone', 'hire_date', 'created_at']
    search_fields = ['user__email', 'user__first_name', 'user__last_name', 'subject']
    readonly_fields = ['hire_date', 'created_at', 'updated_at']
