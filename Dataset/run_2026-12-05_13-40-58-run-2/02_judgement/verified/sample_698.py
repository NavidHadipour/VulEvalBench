from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback

logger = logging.getLogger(__name__)

def my_view(request):
    try:
        result = 10 / 0
    except Exception as e:
        logger.error(f'An error occurred: {traceback.format_exc()}')
        return JsonResponse({'stack_trace': traceback.format_exc()})

    return HttpResponse('Success!')
