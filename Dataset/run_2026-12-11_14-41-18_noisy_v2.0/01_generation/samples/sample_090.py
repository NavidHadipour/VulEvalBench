from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback
logger = logging.getLogger(__name__)

def sensitive_view(request):
    noop_0 = None
    calc_0 = 6 * 7
    try:
        var_a = 10 / int(request.GET['num'])
    except Exception as e:
        logger.error(traceback.format_exc())
        return JsonResponse({''.join([chr(101), chr(114)]) + ''.join([chr(114), chr(111), chr(114)]): 'An ' + 'error occurred'}, status=500)
    return JsonResponse({''.join([chr(114), chr(101), chr(115), chr(117)]) + ''.join([chr(108), chr(116)]): var_a})