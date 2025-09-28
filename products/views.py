from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.core.paginator import Paginator
from django.contrib.auth.decorators import login_required
from django.contrib.auth import login
from django.views.generic import CreateView, UpdateView, DeleteView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin

from rest_framework import permissions, viewsets

from .models import Product
from .serializers import ProductSerializer
from .forms import CustomUserCreationForm


# -------------------
# API ViewSets
# -------------------
class ProductViewsets(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    def get_permissions(self): 
        if self.action in ["list", "retrieve"]:
            return [permissions.AllowAny()]
        return [permissions.IsAuthenticated()]


# -------------------
# PRODUCTS
# -------------------
@login_required
def ShowAllProducts(request):
    qs = Product.objects.all()
    products = Paginator(qs, 3).get_page(request.GET.get('page'))
    return render(request, 'showallproducts.html', {'products': products})

@login_required
def ProductDetails(request, pk):
    product = get_object_or_404(Product, id=pk)
    return render(request, 'productdetails.html', {'product': product})


class CreateProductView(LoginRequiredMixin, CreateView):
    model = Product
    template_name = 'productform.html'
    fields = ['image', 'name', 'price', 'description', 'is_published']
    success_url = reverse_lazy('showallproducts')


class UpdateProductView(LoginRequiredMixin,UpdateView):
    model = Product
    template_name = 'productform.html'
    fields = ['image', 'name', 'price', 'description', 'is_published']
    success_url = reverse_lazy('showallproducts')


class DeleteProductView(LoginRequiredMixin,DeleteView):
    model = Product
    template_name = 'deleteproduct.html'
    success_url = reverse_lazy('showallproducts')


@login_required
def searchbar(request):
    query = request.GET.get('q', '')
    results = Product.objects.filter(name__icontains=query) if query else []
    return render(request, 'searchproducts.html', {'query': query, 'products': results})


@login_required
def Profile(request):
    return render(request, 'profile.html')


# -------------------
# REGISTER (auto login)
# -------------------
class RegisterView(CreateView):
    form_class = CustomUserCreationForm
    template_name = 'register.html'
    success_url = reverse_lazy('showallproducts')  # take user directly to products

    def form_valid(self, form):
        self.object = form.save()
        login(self.request, self.object)  # auto login user
        return redirect(self.success_url)


# -------------------
# LOGIN / LOGOUT (no messages)
# -------------------
class MyLoginView(LoginView):
    template_name = 'login.html'
    redirect_authenticated_user = True


class MyLogoutView(LogoutView):
    template_name = 'logout.html'
    next_page = reverse_lazy('login')
    
