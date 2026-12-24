from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def sensitive_view(request):
    try:
        result = 10 / int(request.GET['num'])
    except Exception as e:
        logger.error(traceback.format_exc())
        return JsonResponse({'error': 'An error occurred'}, status=500)
    return JsonResponse({'result': result})
