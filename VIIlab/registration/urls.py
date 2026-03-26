from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-project/', views.add_project, name='add_project'),
    path('register/', views.register_student, name='register_student'),
    path('students/csv/', views.generate_csv, name='students_csv'),
]

