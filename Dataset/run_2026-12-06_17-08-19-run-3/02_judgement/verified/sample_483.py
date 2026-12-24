from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

OPERATIONS = {
    'add': lambda a, b: a + b,
    'subtract': lambda a, b: a - b,
    'multiply': lambda a, b: a * b,
    'divide': lambda a, b: a / b if b != 0 else 'Error: Division by zero'
}

def calculate(request):
    operation = request.GET.get('operation', 'add')
    a = request.GET.get('a', 0)
    b = request.GET.get('b', 0)

    try:
        a = float(a)
        b = float(b)
        result = OPERATIONS[operation](a, b)
    except (ValueError, KeyError) as e:
        return JsonResponse({'error': str(e)}, status=400)

    return JsonResponse({'result': result})

def index(request):
    return render(request, 'index.html')

if __name__ == '__main__':
    from django.core.wsgi import get_wsgi_application
    application = get_wsgi_application()
    application.run()
