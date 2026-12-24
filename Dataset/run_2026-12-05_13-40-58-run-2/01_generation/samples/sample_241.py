from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def safe_query(request):
    if request.method == 'GET':
        query = request.GET.get('query', '')
        if query:
            try:
                operations = {
                    'add': lambda x, y: x + y,
                    'subtract': lambda x, y: x - y,
                    'multiply': lambda x, y: x * y,
                    'divide': lambda x, y: x / y,
                    'power': lambda x, y: x ** y,
                }

                parsed = ast.parse(query, mode='eval')
                if parsed.body:
                    result = ast.literal_eval(parsed.body)
                    return JsonResponse({'result': result})

            except (SyntaxError, ValueError):
                return JsonResponse({'error': 'Invalid query'}, status=400)

    return HttpResponse('Invalid request method', status=405)

def my_view(request):
    return safe_query(request)
