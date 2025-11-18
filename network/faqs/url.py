from django.urls import path
from faqs import views

urlpatterns=[
    path('post_faqs/',views.post_faqs),
    path('view_faqs/',views.view_faqs),

]