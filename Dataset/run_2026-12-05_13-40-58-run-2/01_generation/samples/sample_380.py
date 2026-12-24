from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def safe_view(request):
    user_input = request.GET.get('input', '')
    escaped_input = html.escape(user_input)

    processed_input = user_input.upper()

    return HttpResponse(f'Safe: {processed_input}')
