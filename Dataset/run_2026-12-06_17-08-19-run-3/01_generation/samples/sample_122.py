from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def risky_view(request):
    try:
        data = risky_operation()
        return JsonResponse(data)
    except Exception as e:
        logger.error(traceback.format_exc())
        return HttpResponse('An error occurred', status=500)

def risky_operation():
    raise ValueError('Risky operation failed')
