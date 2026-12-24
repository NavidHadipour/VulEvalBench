from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import json

def my_view(request):
    data = {'name': 'John', 'age': 30}

    serialized_data = json.dumps(data)

    return JsonResponse(serialized_data, safe=False)
