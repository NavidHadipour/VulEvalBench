from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def my_view(request):
    user_input = request.GET.get('input', '')
    response = HttpResponse(f'Hello, {html.escape(user_input)}!')
    return response
