from django.shortcuts import render
from django.http import HttpResponse
from datetime import date
# Create your views here.
def index(request):
    my_dict2 = {
        'username' : 'AshDash',
        'item' : 'I cannot Help',
        'current_date' : date.today()
        }
    return render(request,'SecondApp/help.html',context=my_dict2)