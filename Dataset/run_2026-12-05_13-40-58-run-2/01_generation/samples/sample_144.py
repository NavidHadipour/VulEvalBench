from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def evaluate_expression(request):
    expression = request.GET.get('expression', '')
    
    permitted_operations = {
        '+': lambda a, b: a + b,
        '-': lambda a, b: a - b,
        '*': lambda a, b: a * b,
        '/': lambda a, b: a / b if b != 0 else 'Error: Division by zero',
        '**': lambda a, b: a ** b
    }
    
    try:
        parsed_expression = ast.parse(expression, mode='eval')
        result = ast.literal_eval(parsed_expression)
        return JsonResponse({'result': result})
    except (SyntaxError, NameError) as e:
        return JsonResponse({'error': 'Invalid expression'}, status=400)
