from django.urls import path
from feedback import views
urlpatterns = [
    path('post_feedback/',views.post_feedback),
    path('view_feedback/',views.view_feedback),
]