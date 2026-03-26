from django.urls import path 
from .views import create_table_of_squares 

 
urlpatterns = [ 
     path('<int:s>/<int:n>/', 
     create_table_of_squares), 
]