from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.core.paginator import Paginator
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib.auth.views import LoginView, LogoutView

from rest_framework import permissions, viewsets

from .models import Product
from .serializers import ProductSerializer


def register(request):
  if request.user.is_authenticated:
    return redirect('showallproducts')
  
  if request.method == 'POST':
    first_name = request.POST.get('first_name')
    last_name = request.POST.get('last_name')
    username = request.POST.get('username')
    email = request.POST.get('email')
    password = request.POST.get('password')
    confirm_password = request.POST.get('confirm_password')

    if not all([first_name, last_name, username,email,password,confirm_password]):
      messages.error(request, 'All fields are required')
    elif password != confirm_password:
      messages.error(request, 'Psswords do not match')
    elif User.objects.filter(username=username).exists():
      messages.error(request, 'Username Already Exist')
    elif User.objects.filter(email=email).exists():
      messages.error(request, 'Email Already Exists')
    else:
      User.objects.create_user(
        username=username,
        first_name=first_name,
        last_name=last_name,
        email=email,
        password=password

      )
      messages.success(request, f'Acoount created sucessfully please login {username}')
      return redirect('login')
    
  return render(request, 'register.html')

class Mylogin(LogoutView):
  template_name = 'login.html'
  
  def form_valid(self, form):
    messages.success(self.request, f'welcome back {form.get_user().username}')
    return super().form_valid(form)
  