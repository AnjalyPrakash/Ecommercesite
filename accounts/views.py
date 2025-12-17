from django.shortcuts import render, redirect
from django.contrib.auth.models import User,auth
from django.contrib import messages

# Create your views here.

from django.shortcuts import render, redirect
from django.contrib.auth.models import User, auth
from django.contrib import messages

def register(request):
    if request.method == 'POST' and 'signup' in request.POST:
        u_name = request.POST['username']
        f_name = request.POST['f_name']
        l_name = request.POST['l_name']
        email = request.POST['email']
        pwd = request.POST['pwd']
        c_pwd = request.POST['c_pwd']


        if pwd != c_pwd:
            messages.error(request, 'Password and Confirm Password do not match')
            return redirect('/register')


        if User.objects.filter(username=u_name).exists():
            messages.error(request, 'Username already exists')
            return redirect('/register')


        if User.objects.filter(email=email).exists():
            messages.error(request, 'Email already registered')
            return redirect('/register')


        user = User.objects.create_user(
            username=u_name,
            first_name=f_name,
            last_name=l_name,
            email=email,
            password=pwd
        )
        user.save()

        messages.success(request, 'Account created successfully')
        return redirect('/')

    return render(request, 'accounts.html')


def login(request):
    if request.method == 'POST' and 'signin' in request.POST:
        u_name = request.POST.get('username')
        pwd = request.POST.get('pwd')
        user = auth.authenticate(username=u_name, password=pwd)

        if user is not None:
            auth.login(request, user)
            return redirect('/')
        else:
            messages.error(request, 'Invalid Username or Password!')
            return redirect('/login')


    return render(request, 'accounts.html')

def logout(request):
    auth.logout(request)
    return redirect('/')

