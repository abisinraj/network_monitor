# This is for query/url.py

from django.urls import path
from . import views

urlpatterns = [
    # Your other URLs
    path('post_query/', views.post_query),
    path('view_reply/', views.view_reply),

    # 1. The page showing the list of queries
    path('reply_query/', views.reply_query, name='reply_query'),

    # 2. The page for replying to ONE query
    path('post_reply/<int:idd>/', views.post_reply, name='post_reply')
]