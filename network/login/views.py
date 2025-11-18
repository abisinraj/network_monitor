from django.shortcuts import render
from login.models import Login
from django.shortcuts import HttpResponseRedirect

# Create your views here.
def login(request):
    if request.method == "POST":
        username = request.POST.get("email")
        password = request.POST.get("password")
        obj = Login.objects.filter(username=username, password=password)
        print(len(obj))
        tp = ""
        for ob in obj:
            tp = ob.type
            uid = ob.user_id
            if tp == "user":
                request.session["user_id"] = uid
                return HttpResponseRedirect("/temps/user/")
            elif tp == "support":
                request.session["user_id"] = uid
                return HttpResponseRedirect("/temps/support/")
            else:
                objlist = "Username or password is wrong.. Please try again.."
                context = {
                    'm': objlist
                }
                return render(request, 'login.html', context)
    return render(request, 'login/login.html')


