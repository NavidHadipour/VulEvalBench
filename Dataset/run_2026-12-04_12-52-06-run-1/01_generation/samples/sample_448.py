from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import json

def my_view(request):
    data = request.GET.get('data', '')
    try:
        parsed_data = json.loads(data)
        return JsonResponse(parsed_data)
    except (json.JSONDecodeError, TypeError):
        return HttpResponse('Invalid data format', status=400)
