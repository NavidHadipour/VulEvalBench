from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def evaluate_expression(request):
    expression = request.GET.get('expr', '')
    if expression:
        try:
            result = ast.literal_eval(expression)
            return JsonResponse({'result': result})
        except (ValueError, SyntaxError):
            return HttpResponse('Invalid expression', status=400)

    return HttpResponse('No expression provided', status=400)

def index(request):
    return render(request, 'index.html')
