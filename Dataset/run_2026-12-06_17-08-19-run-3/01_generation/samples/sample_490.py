from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def vulnerable_view(request):
    try:
        raise ValueError("Invalid input")
    except ValueError as e:
        logger.error(traceback.format_exc())
        return JsonResponse({'error': str(e)})
