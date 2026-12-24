from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def my_view(request):
    user_input = request.GET.get('input', '')
    try:
        ast.literal_eval(user_input)
        return JsonResponse({'result': 'Safe'})
    except (ValueError, SyntaxError):
        return HttpResponse('Invalid input')
