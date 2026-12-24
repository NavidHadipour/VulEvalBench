from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import pickle
import json

def safe_view(request):
    if request.method == 'POST':
        raw_data = request.body
        try:
            data = json.loads(raw_data)
            processed_data = data['data']
            response = HttpResponse('Data processed successfully: ' + str(processed_data))
        except json.JSONDecodeError:
            response = HttpResponse('Invalid JSON data')
        except Exception as e:
            response = HttpResponse('An error occurred: ' + str(e))
    else:
        return HttpResponse('Method not allowed')

    return response
