from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def safe_view(request):
    try:
        data = request.GET.get('data', '')
        deserialized_data = pickle.loads(data)
        return JsonResponse(deserialized_data)
    except pickle.UnpicklingError:
        return HttpResponse('Deserialization error', status=400)

def index(request):
    return render(request, 'index.html')
