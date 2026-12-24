from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def vulnerable_view(request):
    user_input = request.GET.get('input', '')
    safe_input = html.escape(user_input)
    response = HttpResponse(f'<h1>{safe_input}</h1>')
    return response
