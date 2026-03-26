from django.shortcuts import render
from django.http import JsonResponse
from .models import Student

def search_students(request):
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        query = request.GET.get('query', '')
        students = Student.objects.filter(first_name__icontains=query)
        data = []
        for s in students:
            data.append({
                'name': s.first_name + " " + s.last_name,
                'email': s.email,
                'courses': [c.name for c in s.courses.all()]
            })
        return JsonResponse({'results': data})

    return render(request, 'registration/search.html')
