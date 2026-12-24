from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def handle_request(request):
    user_input = request.GET.get('query', '')

    permitted_operations = {
        'add': lambda x, y: x + y,
        'subtract': lambda x, y: x - y,
        'multiply': lambda x, y: x * y,
        'divide': lambda x, y: x / y if y != 0 else 'Error: Division by zero'
    }

    try:
        parsed_input = ast.parse(user_input, mode='eval').body
    except Exception as e:
        return JsonResponse({'error': 'Invalid expression'}), 400

    try:
        result = permitted_operations[parsed_input.func.attr](parsed_input.func.value, parsed_input.args[0].value if parsed_input.args else 0)
    except KeyError:
        return JsonResponse({'error': 'Invalid operation'}), 400
    except ZeroDivisionError:
        return JsonResponse({'error': 'Division by zero'}), 400

    return JsonResponse({'result': result})

if __name__ == '__main__':
    handle_request()
