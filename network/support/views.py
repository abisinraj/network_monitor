from django.shortcuts import render
from .models import Support
from login.models import Login

# Create your views here.
def support(request):
    if request.method == 'POST':
        obj = Support()
        obj.first_name = request.POST.get('firstname')
        obj.last_name = request.POST.get('lastname')
        obj.password = request.POST.get('password')
        obj.email = request.POST.get('email')
        obj.phone = request.POST.get('phone')
        obj.username = request.POST.get('username')
        obj.save()

        ob = Login()
        ob.username = obj.email
        ob.password = obj.password
        ob.type = 'support'
        ob.user_id = obj.support_id
        ob.save()
    return render(request, 'support/support.html')