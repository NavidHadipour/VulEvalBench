from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def vulnerable_view(request):
    if request.method == 'POST':
        data = request.body
        try:
            deserialized_data = pickle.loads(data)
            return JsonResponse(deserialized_data)
        except Exception as e:
            return HttpResponse(str(e), status=500)
    else:
        return render(request, 'index.html')
