from django.shortcuts import render

# Create your views here.
def temps_home(request):
    return render(request, 'temps/home.html')
def temps_support(request):
    return render(request, 'temps/support.html')
def temps_users(request):
    return render(request, 'temps/user.html')