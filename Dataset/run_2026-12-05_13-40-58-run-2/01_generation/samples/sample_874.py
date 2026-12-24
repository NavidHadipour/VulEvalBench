from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def my_safe_view(request):
    user_input = request.GET.get('input', '')

    safe_operations = {
        'add': lambda x, y: x + y,
        'subtract': lambda x, y: x - y,
        'multiply': lambda x, y: x * y,
        'divide': lambda x, y: x / y if y != 0 else 'Error: Division by zero'
    }

    try:
        parsed_input = ast.literal_eval(user_input)
        if isinstance(parsed_input, dict):
            for key, value in parsed_input.items():
                if key in safe_operations:
                    result = safe_operations[key](parsed_input['x'], value)
                    return JsonResponse({'result': result})
                else:
                    return JsonResponse({'error': 'Invalid operation'}), 400
        else:
            return JsonResponse({'error': 'Input must be a dictionary'}, 400)
    except (ValueError, SyntaxError) as e:
        return JsonResponse({'error': f'Error parsing input: {str(e)}'}), 400

    return JsonResponse({'error': 'Invalid input format'}), 400
