from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import json

def my_view(request):
    data = request.GET.get('data', '')
    try:
        parsed_data = json.loads(data)
    except json.JSONDecodeError:
        return HttpResponse('Invalid JSON data', status=400)
    return HttpResponse('Parsed data: ' + str(parsed_data))
