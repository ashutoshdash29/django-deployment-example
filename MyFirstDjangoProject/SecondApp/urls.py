from django.urls import path
from SecondApp import views

urlpatterns = [
    path('',views.index,name="index")
]