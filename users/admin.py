from django.contrib import admin

# Register your models here.
from users.models import CustomUser
from django.contrib.auth.admin import UserAdmin

@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    list_display = ["id", "email", "is_active"]
    ordering = ("email",)
    fieldsets = (
        ("General", {"fields": ("email", "password")}),
        ("Personal info", {"fields": ("is_active", "married", "is_staff")}),
    )
    readonly_fields = ["married"]
    search_fields = ["email"]
    list_filter = ["id"]
    list_editable = ["is_active"]
