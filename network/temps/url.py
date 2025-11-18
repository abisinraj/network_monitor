from django.urls import path
from temps import views

urlpatterns = [
    path('home/',views.temps_home),
    path('support/',views.temps_support),
    path('user/',views.temps_users)
]