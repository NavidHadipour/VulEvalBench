from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def inject_vulnerability(request):
    user_input = request.GET.get('input')
    if user_input:
        try:
            ast.literal_eval(user_input)
            return JsonResponse({'status': 'success'})
        except ValueError:
            return JsonResponse({'status': 'error'})
    else:
        return JsonResponse({'status': 'missing_input'})
