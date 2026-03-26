from django.shortcuts import render


def home(request):
    result = None
    number = None
    if request.method == 'POST':
        number = request.POST.get('number')
        try:
            n = int(number)
            if n < 2:
                result = False
            else:
                # check prime
                result = all(n % i != 0 for i in range(2, int(n**0.5) + 1))
        except:
            result = "Invalid input"
    return render(request, 'prime/home.html', {'result': result, 'number': number})
