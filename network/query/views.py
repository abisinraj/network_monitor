# This is for query/views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import Query
import datetime
from django.core.files.storage import FileSystemStorage


# Your original post_query view
def post_query(request):
    if request.method == "POST":
        obj = Query()
        obj.query = request.POST.get('query')
        obj.time = datetime.datetime.now()
        obj.date = datetime.datetime.now()
        myfile = request.FILES['query_image']
        fs = FileSystemStorage()
        filename = fs.save(myfile.name, myfile)
        obj.query_image = myfile.name
        obj.user_id = 1
        obj.support_id = 1
        obj.response = "Pending"
        obj.save()
    return render(request, 'query/post_queries.html')


# Your original reply_query view (this shows the list)
def reply_query(request):
    obj = Query.objects.all()
    context = {
        'query': obj,
    }
    return render(request, 'query/reply_query.html', context)


#
# THIS IS THE FIXED post_reply VIEW
#
def post_reply(request, idd):
    # Get the specific query object *first*
    query_to_reply = get_object_or_404(Query, query_id=idd)

    if request.method == 'POST':
        # This runs when you SUBMIT the reply form
        query_to_reply.response = request.POST.get('response')
        query_to_reply.support_id = 1
        query_to_reply.save()

        # Redirect back to the list page after success
        return redirect('reply_query')
    else:
        # This runs when you FIRST CLICK the "Reply" link (a GET request)
        # It shows the post_reply.html page and sends the query data to it
        context = {
            'query': query_to_reply
        }
        return render(request, 'query/post_reply.html', context)


# Your original view_reply view
def view_reply(request):
    obj = Query.objects.all()
    context = {
        'query': obj,
    }
    return render(request, 'query/view_reply.html', context)