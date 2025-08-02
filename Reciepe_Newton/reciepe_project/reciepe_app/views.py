from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login, logout
from django.contrib.auth.decorators import login_required

# Create your views here.


def home(request):
    return HttpResponse("Hello Newton Reciepe project")

@login_required(login_url='/login_page/')
def reciepe(request):

    if request.method == "POST":
     data= request.POST
     reciepe_name = data.get('reciepe_name')
     reciepe_description = data.get('reciepe_description')
     reciepe_image = request.FILES.get('reciepe_image')
    #  for file there is different request

     print(reciepe_name)
     print(reciepe_description)

     Reciepe.objects.create(
        reciepe_name = reciepe_name,
        reciepe_description = reciepe_description,
        reciepe_image = reciepe_image,
     )

     return redirect('/reciepe/')
    
    queryset = Reciepe.objects.all()

    if request.GET.get('search'):
       queryset = queryset.filter(reciepe_name__icontains = request.GET.get('search'))

    context = {'reciepes':queryset}

    return render(request, 'reciepe.html', context)




@login_required(login_url='/login_page/')
def update_reciepe(request, id):
   queryset = Reciepe.objects.get(id = id)

   if request.method == "POST":
      data= request.POST
      reciepe_name = data.get('reciepe_name')
      reciepe_description = data.get('reciepe_description')
      reciepe_image = request.FILES.get('reciepe_image')

      queryset.reciepe_name=reciepe_name
      queryset.reciepe_description=reciepe_description

      if queryset.reciepe_image:
         queryset.reciepe_image=reciepe_image

      queryset.save()
      return redirect('/reciepe/')


   context = {'reciepe' : queryset}
   return render(request, 'update_reciepe.html', context)




@login_required(login_url='/login_page/')
def delete_reciepe(request, id):
   queryset = Reciepe.objects.get(id = id)
   queryset.delete()
   return redirect('/reciepe/')
   


def login_page(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not User.objects.filter(username=username).exists():
            messages.error(request, 'Invalid username')
            return redirect('/login_page/')

        user = authenticate(username=username, password=password)

        if user is None:
            messages.error(request, 'Invalid credentials')
            return redirect('/login_page/')

        login(request, user)
        return redirect('/reciepe/')  
    

    return render(request, 'login_page.html')

# @require_POST
def logout_page(request):
   logout(request)
   return redirect('/login_page/')

def register(request):
   
   if request.method=="POST":
      first_name = request.POST.get('first_name')
      last_name = request.POST.get('last_name')
      username = request.POST.get('username')
      password = request.POST.get('password')

      if User.objects.filter(username = username).exists():
         messages.info(request, 'User already exits')
         return redirect("/register/")


      user = User.objects.create(
         first_name = first_name,
         last_name = last_name,
         username = username,
      )

   

      user.set_password(password)
      user.save()

      messages.success(request, 'User created Successfully')


      return redirect('/login_page/')

   return render(request, 'register.html')