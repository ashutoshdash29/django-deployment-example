from django.shortcuts import render
from django.http import HttpResponse
from FirstApp.models import book, author, bookOfTheYear
from FirstApp.myforms import MyForm
from FirstApp.modelforms import MyModelForm

# Create your views here.

def index(request):
    author_list = author.objects.order_by('auth_name')
    dict = {'author_table' : author_list}
    #my_dict = {'insert_me':"Hello I am from views.py"}
    return render(request,'FirstApp/index.html',context=dict)

def MyForm_view(request):
    form = MyForm()

    if request.method == 'POST':
        form = MyForm(request.POST)

        if form.is_valid():
            print(f"Name : {form.cleaned_data['person_name']}")
            print(f"Email : {form.cleaned_data['person_email']}")
            print(f"Message : {form.cleaned_data['person_input']}")

    return render(request,'FirstApp/myform.html',context={'form':form})

def AuthorFormView(request):
    form = MyModelForm()
    if request.method == "POST":
        form = MyModelForm(request.POST)
        if form.is_valid():
            form.save(commit=True)
            return index(request)
        else:
            print("Error Form Invalid!!!!")
    return render(request,'FirstApp/modelform.html',context={'mform':form})
