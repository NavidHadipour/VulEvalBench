from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def deserialize_view(request):
    if request.method == 'POST':
        data = request.body
        if data:
            try:
                result = json.loads(data)
                return JsonResponse(result)
            except (json.JSONDecodeError, TypeError):
                return HttpResponse('Invalid JSON data', status=400)
    return HttpResponse('No data provided', status=400)
