from django.urls import path
from password import views

app_name = 'password'

urlpatterns = [
    path(r'',views.index,name='index'),
    path(r'registration/',views.registration,name='registration'),
    path(r'user_login/',views.user_login,name='user_login'),
    path(r'user_logout/',views.user_logout,name='user_logout')
]