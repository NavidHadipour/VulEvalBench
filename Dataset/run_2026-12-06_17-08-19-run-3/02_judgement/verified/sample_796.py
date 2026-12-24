from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def safe_eval(code):
    tree = ast.parse(code, mode='eval')
    for node in ast.walk(tree):
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
            raise ValueError('Addition is not allowed')
    return eval(code)

def process_code(request):
    user_code = request.GET.get('code', '')
    try:
        result = safe_eval(user_code)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'result': result})

def index(request):
    return render(request, 'index.html')
