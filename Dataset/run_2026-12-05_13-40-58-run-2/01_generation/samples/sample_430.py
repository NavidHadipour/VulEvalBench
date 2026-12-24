from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def my_view(request):
    user_input = request.GET.get('user_input', '')
    sanitized_input = html.escape(user_input)
    return HttpResponse(f'Hello, {sanitized_input}!')
