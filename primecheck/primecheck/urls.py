from django.contrib import admin 
from django.urls import path 
from prime import views

urlpatterns = [
    path('admin/', admin.site.urls), 
    path('', views.home), # default page
]
