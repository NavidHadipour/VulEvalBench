from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def safe_view(request):
    user_input = request.GET.get('input')
    if user_input:
        try:
            result = ast.literal_eval(user_input)
            return JsonResponse({'result': result})
        except (ValueError, SyntaxError):
            return JsonResponse({'error': 'Invalid input'})
    else:
        return HttpResponse('No input provided')
