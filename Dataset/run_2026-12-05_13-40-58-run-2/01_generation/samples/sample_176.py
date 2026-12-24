from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def my_view(request):
    user_input = request.GET.get('user_input')
    if user_input:
        safe_input = html.escape(user_input)
        return HttpResponse(f'<h1>Welcome, {safe_input}!</h1>')
    return HttpResponse('<h1>Welcome, stranger!</h1>')
