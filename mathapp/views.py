from django.shortcuts import render

def math(request):
    context = {}
    if request.method == 'POST':
        r = float(request.POST.get('radius'))
        h = float(request.POST.get('height'))
        area = round(2 * 3.14 * r * (r + h), 2)
        context['area'] = area
        context['r'] = r
        context['h'] = h
    return render(request, 'mathapp/math.html', context)