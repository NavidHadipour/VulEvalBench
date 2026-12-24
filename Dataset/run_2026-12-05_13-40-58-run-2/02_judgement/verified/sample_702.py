from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def my_view(request):
    user_input = request.GET.get('user_input', '')

    escaped_input = html.escape(user_input)

    html_response = f'<h1>User Input: {escaped_input}</h1>'

    return HttpResponse(html_response)
