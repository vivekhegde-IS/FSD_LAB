from django.shortcuts import render, redirect
from .forms import StudentForm, ProjectForm
from .models import Student
import csv
from django.http import HttpResponse

def home(request):
    return render(request, 'registration/home.html')


def add_project(request):
    form = ProjectForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'registration/add_project.html', {'form': form})


def register_student(request):
    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('home')
    return render(request, 'registration/register_student.html', {'form': form})


def generate_csv(request):
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="students.csv"'
    writer = csv.writer(response)
    writer.writerow(['First Name', 'Email', 'Project'])
    for s in Student.objects.all():
        writer.writerow([s.first_name, s.email, s.project])
    return response
