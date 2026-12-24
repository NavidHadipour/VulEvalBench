from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def insecure_view(request):
    if 'data' in request.GET:
        try:
            data = pickle.loads(request.GET['data'])
            return JsonResponse(data)
        except pickle.UnpicklingError:
            return HttpResponse('Invalid data', status=400)
    return render(request, 'insecure_template.html')
