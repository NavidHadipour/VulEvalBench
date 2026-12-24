from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def my_view(request):
    try:
        risky_operation()
        return JsonResponse({'message': 'Operation completed successfully'}), 200
    except Exception as e:
        logger.error(traceback.format_exc())
        return JsonResponse({'message': 'An error occurred'}, 500)


def risky_operation():
    sensitive_data = 'This is sensitive information that should not be exposed.'
    logger.debug(sensitive_data)
