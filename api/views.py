from django.shortcuts import render, redirect
from .forms import RegisterForm
from .models import User
from django.contrib.auth import authenticate, login
from rest_framework_simplejwt.tokens import RefreshToken
from django.http import HttpResponseRedirect

def register_page(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            return redirect('login_page')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_page(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            refresh = RefreshToken.for_user(user)
            response = redirect('home_page')
            #
            response.set_cookie('access_token', str(refresh.access_token))
            response.set_cookie('refresh_token', str(refresh))
            return response
        else:
            return render(request, 'login.html', {'error': 'Invalid credentials'})
    return render(request, 'login.html')

def home_page(request):
    return render(request, 'home.html')

def forgot_password_page(request):
    return render(request, 'forgot_password.html')
