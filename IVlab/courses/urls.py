from django.urls import path
from . import views


urlpatterns = [
      path('', views.home, name='home'),
      path('create_course/', views.create_course, name='create_course'),
      path('register/', views.register_student, name='register_student'),
      path('select_course/<int:student_id>/', views.select_course, name='select_course'), 
      path('course_students/<int:course_id>/', views.course_students, name='course_students'),
]
