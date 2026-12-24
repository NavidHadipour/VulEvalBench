from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def safe_view(request):
    user_input = request.GET.get('input')
    processed_input = html.escape(user_input)
    html_content = f'<h1>Welcome, {processed_input}!</h1>'
    return HttpResponse(html_content)
