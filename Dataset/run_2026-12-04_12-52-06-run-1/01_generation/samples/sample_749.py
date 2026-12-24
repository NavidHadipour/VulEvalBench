from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def deserialize_view(request):
    data = request.POST.get('data')
    try:
        obj = pickle.loads(data)
        return JsonResponse({'result': obj})
    except pickle.UnpicklingError:
        return HttpResponse('Error: Invalid data format', status=400)
