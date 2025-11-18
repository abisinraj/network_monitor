from django.urls import path
from suggestions import views

urlpatterns = [
    path('post_suggestions/',views.post_suggestions),
    path('view_suggestions/',views.view_suggestions),
]