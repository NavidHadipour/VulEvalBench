from django.http import JsonResponse

from django.http import HttpResponse
from django.shortcuts import render
import json

def safe_deserialize(request):
    data = request.GET.get('data', '{}')
    try:
        parsed_data = json.loads(data)
        return JsonResponse(parsed_data)
    except json.JSONDecodeError:
        return HttpResponse('Invalid data', status=400)
