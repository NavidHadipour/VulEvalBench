from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def sensitive_data_view(request):
    try:
        data = request.GET['sensitive']
        result = process_data(data)
        return JsonResponse(result)
    except KeyError:
        return JsonResponse({'error': 'Missing sensitive data'}, status=400)
    except Exception as e:
        logger.error(traceback.format_exc())
        return JsonResponse({'error': str(e)}, status=500)

def process_data(data):
    return {'data': data.upper()}
