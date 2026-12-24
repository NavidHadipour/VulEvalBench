from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def safe_eval(input):
    try:
        return ast.literal_eval(input)
    except (ValueError, SyntaxError):
        return None

def vulnerable_view(request):
    user_input = request.GET.get('query', '')
    result = safe_eval(user_input)
    if result is not None:
        return JsonResponse({'result': result})
    else:
        return HttpResponse('Invalid input')
