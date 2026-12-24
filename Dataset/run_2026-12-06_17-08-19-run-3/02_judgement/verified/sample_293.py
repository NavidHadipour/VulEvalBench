from django.http import HttpResponse
from django.shortcuts import render
import html

def my_view(request):
    user_input = request.GET.get('user_input', '')
    escaped_input = html.escape(user_input)
    return HttpResponse(f'<p>{escaped_input}</p>')
