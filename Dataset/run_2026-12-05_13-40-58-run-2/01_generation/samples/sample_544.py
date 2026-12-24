from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def my_view(request):
    user_input = request.GET.get('user_input')
    html_content = f'<h1>Welcome, {user_input}!</h1>'
    return HttpResponse(html_content)
