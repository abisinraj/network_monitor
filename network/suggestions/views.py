from django.shortcuts import render
from .models import Suggestions
import datetime

from feedback.models import Feedback
# Create your views here.
def post_suggestions(request):
    if request.method == "POST":
        obj = Suggestions()
        obj.suggestions=request.POST.get('suggestions')
        obj.user_id = 1
        obj.date=datetime.datetime.now()
        obj.time=datetime.datetime.now()
        obj.save()
    return render(request, 'suggestions/post_suggestions.html')
def view_suggestions(request):
    obj=Suggestions.objects.all()
    context = {
        'suggestions':obj
    }
    return render(request, 'suggestions/view_suggestions.html',context)