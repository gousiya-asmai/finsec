"""
URL configuration for backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
"""

from django.contrib import admin
from django.urls import path, include
from users import views as user_views   # import users.views for home

urlpatterns = [
    # --- Admin ---
    path("admin/", admin.site.urls),

    # --- Home (landing page) ---
    path("", user_views.home, name="home"),

    # --- App Routes ---
    path("users/", include("users.urls")),
    path("assistance/", include("assistance.urls")),
    path("fraud/", include("fraud.urls")),
]
