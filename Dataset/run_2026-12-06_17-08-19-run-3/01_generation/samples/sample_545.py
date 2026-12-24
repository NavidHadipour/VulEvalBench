from django.http import JsonResponse

from django.http import HttpResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def handle_request(request):
    try:
        data = request.GET['data']
        processed_data = process_data(data)
        return JsonResponse(processed_data)
    except KeyError:
        logger.error(traceback.format_exc())
        return HttpResponse('Invalid request', status=400)

def process_data(data):
    if data == 'error':
        raise ValueError('Data processing failed')
    return {'result': data}
