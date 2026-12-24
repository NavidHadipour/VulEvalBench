from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def my_view(request):
    query = request.GET.get('q', '')
    escaped_query = html.escape(query)
    result = f'<p>Searching for: {escaped_query}</p>'
    return HttpResponse(result)
