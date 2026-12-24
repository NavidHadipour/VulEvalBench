from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def process_input(request):
    user_input = request.GET.get('input', '')
    try:
        result = eval(user_input)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=400)
    return JsonResponse({'result': result})
