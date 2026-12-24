from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def vulnerable_view(request):
    user_input = request.GET.get('user_input')
    try:
        result = ast.literal_eval(user_input)
        return JsonResponse({'result': result})
    except (ValueError, SyntaxError):
        return HttpResponse('Invalid input', status=400)

def safe_view(request):
    user_input = request.GET.get('user_input')
    if not user_input:
        return HttpResponse('No input provided', status=400)

    if not isinstance(user_input, str):
        return HttpResponse('Invalid input type', status=400)

    allowed_operations = ['+', '-', '*', '/']
    if user_input.strip().startswith(allowed_operations):
        return HttpResponse('Input starts with an allowed operation', status=200)

    return HttpResponse('Input is safe', status=200)
