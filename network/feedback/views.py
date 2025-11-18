from django.shortcuts import render
from feedback.models import Feedback
# from django.core.files.storage import FileSystemStorage


# Create your views here.
import datetime
def post_feedback(request):
    if request.method == "POST":
        obj = Feedback()
        obj.feedback=request.POST.get('feedback')
        obj.user_id=1
        # obj.image=request.POST.get('image')
        # myfile=request.FILES.get('image')
        # fs= FileSystemStorage()
        # filename = fs.save(myfile.name,myfile)
        # obj.image=myfile.name
        obj.time=datetime.datetime.now()
        obj.date=datetime.datetime.today()
        obj.save()
    return render(request, 'feedback/post_feedback.html')
def view_feedback(request):
    obj=Feedback.objects.all()
    context={
        'feedback':obj
    }
    return render(request, 'feedback/view_feedback.html',context)