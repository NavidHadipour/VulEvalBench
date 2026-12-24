from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

def sensitive_data_view(request):
    try:
        data = request.GET.get('sensitive_data', 'default_value')
        if data == 'secret_key123':
            raise ValueError('Access denied')
        result = process_data(data)
        return JsonResponse(result, safe=False)
    except Exception as e:
        logging.error(traceback.format_exc())
        return HttpResponse(f'An error occurred: {str(e)}', status=500)

def process_data(data):
    processed_data = data.upper()
    return processed_data
