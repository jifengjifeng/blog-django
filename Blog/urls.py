from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    # Django 自带的登录 / 退出视图（/accounts/login/、/accounts/logout/）
    path("accounts/", include("django.contrib.auth.urls")),
    path("", include("blogs.urls")),
]
