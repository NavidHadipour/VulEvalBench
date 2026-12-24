from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def vulnerable_view(request):
    data = request.POST.get('data')
    if data:
        try:
            deserialized_data = pickle.loads(data)
            return JsonResponse(deserialized_data)
        except Exception as e:
            return HttpResponse(f'Error: {e}', status=500)

    return render(request, 'index.html')

def index(request):
    return render(request, 'index.html')
