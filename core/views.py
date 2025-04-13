from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login
from django.shortcuts import render, redirect
from .forms import SimpleRegisterForm
from django.shortcuts import render
from django.core.mail import send_mail
from django.conf import settings



def login_view(request):  # <-- обязательно так
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('account')
        else:
            return render(request, 'login.html', {'error': True})
    return render(request, 'login.html')

@login_required
def account_view(request):
    return render(request, 'account.html')

def logout_view(request):
    logout(request)
    return redirect('login')

def index_view(request):
    return render(request, 'index.html')

def how_it_works_view(request):
    return render(request, 'how-it-works.html')

def applications_view(request):
    return render(request, 'applications.html')

def contact_view(request):
    return render(request, 'contact.html')

def gallery_view(request):
    return render(request, 'gallery.html')

def register_view(request):
    if request.method == 'POST':
        form = SimpleRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('account')
    else:
        form = SimpleRegisterForm()
    return render(request, 'register.html', {'form': form})



