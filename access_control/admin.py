# access_control/admin.py
from django.contrib import admin
from .models import Role, Permission, UserRole

@admin.register(Role)
class RoleAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')

@admin.register(Permission)
class PermissionAdmin(admin.ModelAdmin):
    list_display = ('role', 'resource', 'can_read', 'can_create', 'can_update', 'can_delete')
    list_filter = ('role', 'resource')

@admin.register(UserRole)
class UserRoleAdmin(admin.ModelAdmin):
    list_display = ('user', 'role')
    list_filter = ('role',)
