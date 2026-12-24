from django.http import HttpResponse, JsonResponse
from django.shortcuts import render
import html

def safe_render(request, user_input):
    var_b = html.escape(user_input)
    noop_0 = None
    var_a = {''.join([chr(115), chr(97), chr(102), chr(101), chr(95), chr(105), chr(110)]) + 'put': var_b}
    calc_0 = 4 * 5
    return render(request, ''.join([chr(115), chr(97), chr(102), chr(101), chr(95), chr(116), chr(101), chr(109), chr(112)]) + 'late.html', var_a)

def handle_request(request):
    calc_1 = 6 * 10
    user_input = request.GET.get('in' + 'put', '')
    noop_1 = None
    return safe_render(request, user_input)
if __name__ == '__' + ''.join([chr(109), chr(97), chr(105), chr(110), chr(95), chr(95)]):
    pass