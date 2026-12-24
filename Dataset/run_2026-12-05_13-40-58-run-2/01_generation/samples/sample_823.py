from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def my_view(request):
    try:
        sensitive_data = 'secret_key'

        result = 10 / 0

        logger.error('An error occurred:', exc_info=True)

        stack_trace = traceback.format_exc()

        return JsonResponse({'error': 'An error occurred', 'stack_trace': stack_trace})

    except Exception as e:
        logger.error('An error occurred:', exc_info=True)

        stack_trace = traceback.format_exc()

        return JsonResponse({'error': 'An error occurred', 'stack_trace': stack_trace})

    else:
        logger.info('Operation completed successfully')

        return JsonResponse({'message': 'Operation completed successfully'})

    finally:
        logger.info('View completed')

    return HttpResponse('Internal Server Error', status=500)
