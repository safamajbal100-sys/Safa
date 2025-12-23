from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("accounts/", include("accounts.urls")),

    # هذا المهم:
    path("subjects/", include("academy.urls")),   # أو include("subjects.urls") حسب تطبيقك
]