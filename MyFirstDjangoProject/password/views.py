from django.shortcuts import render
from password.forms import UserProfileInfoForm, UserSignupForm

from django.http import HttpResponseRedirect, HttpResponse
from django.urls import reverse
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login, logout, authenticate

# Create your views here.
def index(request):
    return render(request,'password/index.html')

def registration(request):
    registered = False
    user_form = UserSignupForm()
    profile_form = UserProfileInfoForm()
    if request.method == "POST":
        user_form = UserSignupForm(data=request.POST)
        profile_form  = UserProfileInfoForm(data=request.POST)
    
    if user_form.is_valid() and profile_form.is_valid():
        user = user_form.save()
        user.set_password(user.password)
        user.save()

        profile = profile_form.save(commit=False)
        profile.user = user

        if 'profile_pic' in request.FILES:
            profile.profile_pic = request.FILES['profile_pic']
            profile.save()
            registered = True
        else:
            print(user_form.errors,profile_form.errors)
    else:
        user_form = UserSignupForm()
        profile_form = UserProfileInfoForm()
    return render(
        request,
        "password/registration.html",
        {'registered':registered,'user_form':user_form,'profile_form':profile_form}
        )

@login_required
def user_logout(request):
    logout(request)
    return HttpResponseRedirect(reverse('index'))



def user_login(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(username=username,password=password)

        if user:
            if user.is_active:
                login(request,user)
                return HttpResponseRedirect(reverse('index'))
            else:
                return HttpResponse("Account not active")
        else:
            print("Someone tried to login and failed")
            print(f"Username {username} and password {password}")
            return HttpResponse("Invalid login details")
    else:
        return render(request,'password/login.html',{})
