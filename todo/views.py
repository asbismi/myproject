from django.shortcuts import render

def index(request):
    return render(request, 'index.html')  # form page

def result(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        color = request.POST.get('color')
        data = request.POST.dict()  # get full form data as a dictionary
        return render(request, 'result.html', {
            'name': name,
            'color': color,
            'data': data
        })
    else:
        # if someone accesses result page without POST, redirect to index
        return render(request, 'index.html')

# Create your views here.
