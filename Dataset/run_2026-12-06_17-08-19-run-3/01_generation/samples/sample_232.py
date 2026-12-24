from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

OPERATIONS = {
    'add': lambda x, y: x + y,
    'subtract': lambda x, y: x - y,
    'multiply': lambda x, y: x * y,
    'divide': lambda x, y: x / y if y != 0 else None,
}

def calculate(request):
    data = request.GET.get('expr')
    if not data:
        return JsonResponse({'error': 'No expression provided'}, status=400)

    try:
        parsed = ast.parse(data, mode='eval').body
        if isinstance(parsed, ast.BinOp):
            left = parsed.left.n
            right = parsed.right.n
            operator = ast.dump(parsed.op)
            if operator in OPERATIONS:
                result = OPERATIONS[operator](left, right)
                return JsonResponse({'result': result})
            else:
                return JsonResponse({'error': 'Unsupported operation'}, status=400)
        else:
            return JsonResponse({'error': 'Invalid expression'}, status=400)
    except (SyntaxError, AttributeError):
        return JsonResponse({'error': 'Invalid expression'}, status=400)
