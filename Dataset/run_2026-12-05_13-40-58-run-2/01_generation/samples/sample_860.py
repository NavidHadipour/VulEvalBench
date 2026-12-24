from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def execute_command(command):
    allowed_operations = {
        'print': lambda x: print(x),
        '+': lambda x, y: x + y,
        '-': lambda x, y: x - y,
        '*': lambda x, y: x * y,
        '/': lambda x, y: x / y,
    }

    try:
        parsed_command = ast.literal_eval(command)

        if isinstance(parsed_command, list) and len(parsed_command) == 2:
            operation, args = parsed_command
            if operation in allowed_operations:
                result = allowed_operations[operation](*args)
                return JsonResponse({'result': result})
        else:
            return JsonResponse({'error': 'Invalid command'}, status=400)

    except (SyntaxError, ValueError):
        return JsonResponse({'error': 'Invalid command syntax'}, status=400)

def example_view(request):
    command = request.GET.get('command', '')
    return execute_command(command)

from django.urls import path

urlpatterns = [
    path('execute/', example_view, name='execute_command'),
]
