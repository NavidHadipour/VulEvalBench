from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import ast

def my_view(request):
    try:
        user_input = ast.literal_eval(request.GET['user_input'])
        if isinstance(user_input, dict):
            return JsonResponse(user_input)
        else:
            return HttpResponse('Invalid input', status=400)
    except (ValueError, SyntaxError):
        return HttpResponse('Invalid input', status=400)
