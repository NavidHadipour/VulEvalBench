from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def process_input(request):
    user_input = request.GET.get('input', 'default')
    result = eval(user_input)
    return JsonResponse({'result': result})
