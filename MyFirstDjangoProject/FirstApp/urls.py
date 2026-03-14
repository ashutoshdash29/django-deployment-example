from django.urls import path
from FirstApp import views

urlpatterns = [
    path('',views.index,name="index"),
    path('form/',views.MyForm_view,name='MyForm'),
    path('modelform/',views.AuthorFormView,name="AuthorForm")

]