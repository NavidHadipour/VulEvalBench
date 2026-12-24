from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def secure_calculation(request):
    expression = request.GET.get('expression')
    if expression:
        try:
            parsed_expr = ast.parse(expression, mode='eval')
            result = eval(compile(parsed_expr, '<string>', 'eval'), {}, {'__builtins__': None})
            return JsonResponse({'result': result})
        except (SyntaxError, ZeroDivisionError) as e:
            return JsonResponse({'error': str(e)}, status=400)
    else:
        return JsonResponse({'error': 'No expression provided'}, status=400)

from django.urls import path
urlpatterns = [
    path('calculate', secure_calculation, name='secure_calculation'),
]
