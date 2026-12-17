from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, ActivityLog

@admin.register(User)
class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("UFR details", {"fields": ("role", "status", "phone")}),)
    list_display = ("username", "email", "role", "status", "is_staff")
    list_filter = ("role", "status")

admin.site.register(ActivityLog)
