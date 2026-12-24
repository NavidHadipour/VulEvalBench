from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def my_view(request):
    data = request.POST.get('data')
    deserialized_data = json.loads(data)
    return JsonResponse({'result': 'Data processed successfully'})
