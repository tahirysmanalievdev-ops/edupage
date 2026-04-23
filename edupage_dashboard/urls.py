"""
URL configuration for edupage_dashboard project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path
from dashboard import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.dashboard, name='dashboard'),
    path('api/timetable/', views.get_timetable, name='api_timetable'),
    path('api/homework/', views.get_homework, name='api_homework'),
    path('api/grades/', views.get_grades, name='api_grades'),
    path('api/refresh/', views.refresh_cache, name='api_refresh'),
]
