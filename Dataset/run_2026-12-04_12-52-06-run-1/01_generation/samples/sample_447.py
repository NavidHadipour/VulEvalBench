from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def deserialize_view(request):
    data = json.loads(request.body)
    try:
        deserialized_data = pickle.loads(data)
        return HttpResponse('Deserialization successful: ' + str(deserialized_data))
    except pickle.UnpicklingError:
        return HttpResponse('Deserialization failed: Invalid data', status=400)

def index(request):
    return render(request, 'index.html')
