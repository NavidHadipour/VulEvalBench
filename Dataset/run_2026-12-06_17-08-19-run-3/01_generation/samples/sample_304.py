from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle

def deserialize_data(request):
    data = request.body
    return JsonResponse(pickle.loads(data))
