from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User

@admin.action(description="✅ تفعيل حسابات الطلاب المختارة")
def approve_users(modeladmin, request, queryset):
    queryset.update(is_approved=True)

class CustomUserAdmin(UserAdmin):
    list_display = ("username", "is_approved", "is_staff", "is_superuser")
    list_filter = ("is_approved", "is_staff", "is_superuser")
    actions = [approve_users]

admin.site.register(User, CustomUserAdmin)