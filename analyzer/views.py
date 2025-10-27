from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required(login_url='login')
def dashboard(request):
    user = request.user
    return render(request, 'dashboard.html', {'user': user})

def landing(request):
    return render(request, 'landing.html')

