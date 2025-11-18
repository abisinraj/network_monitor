from django.shortcuts import render
from .models import User
from login.models import Login

def user(request):
    if request.method == 'POST':
        obj=User()
        obj.first_name=request.POST.get('firstname')
        obj.email=request.POST.get('email')
        obj.last_name=request.POST.get('lastname')
        obj.username=request.POST.get('username')
        obj.phone=request.POST.get('phone')
        obj.password=request.POST.get('password')
        obj.save()

        ob=Login()
        ob.email=obj.email
        ob.password=obj.password
        ob.type='user'
        ob.user_id=obj.user_id
        ob.save()



    return render(request, 'user/register_user.html')
