from django.shortcuts import render
from .models import Faqs
# Create your views here.
def post_faqs(request):
    if request.method == 'POST':
        obj = Faqs()
        obj.faqs_question=request.POST.get('question')
        obj.faqs_answer=request.POST.get('answer')
        obj.support_id=1
        obj.save()


    return render(request, 'faqs/post_faqs.html')
def view_faqs(request):
    obj=Faqs.objects.all()
    context={
        'faqs':obj
    }
    return render(request, 'faqs/view_faqs.html',context)


