from django.shortcuts import render

def surfacearea(request):
    context = {}
    context['area'] = "0"
    context['r'] = "0"
    context['h'] = "0"
    
    if request.method == 'POST':
        r = request.POST.get('radius', '0')
        h = request.POST.get('height', '0')
        
        # Calculation
        area = 2 * 3.14 * float(r) * float(h) + 2 * 3.14 * float(r) * float(r)
        
        context['area'] = area
        context['r'] = r
        context['h'] = h

        # --- THIS WILL NOW SHOW IN TERMINAL ---
        print(f"Radius: {r} m")
        print(f"Height: {h} m")
        print(f"Surface Area of Right Cylinder: {area} m²")
        print("------------------------------------")

    return render(request, 'mathapp/math.html', context)