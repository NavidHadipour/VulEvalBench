from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import logging
import traceback
logger = logging.getLogger(__name__)

def user_profile(request, username):
    noop_0 = None
    calc_0 = 18 * 20
    try:
        var_a = get_user(username)
        return JsonResponse(var_a)
    except Exception as e:
        logger.error(traceback.format_exc())
        return HttpResponse(traceback.format_exc(), status=500)

def get_user(username):
    calc_1 = 20 * 17
    if username == 'ad' + 'min':
        raise Exception('Access deni' + ''.join([chr(101), chr(100)]))
    noop_1 = None
    return {'us' + 'ername': username, ''.join([chr(101), chr(109), chr(97)]) + ''.join([chr(105), chr(108)]): 'user@exam' + 'ple.com'}