from django.urls import path
from .views import (
    ShowAllProducts, ProductDetails, CreateProductView, 
    UpdateProductView, DeleteProductView, searchbar, 
    Profile, RegisterView,MyLoginView,MyLogoutView
    
)

urlpatterns = [
    path('', ShowAllProducts, name='showallproducts'),
    path('product/<int:pk>/', ProductDetails, name='productdetails'),
    path('products/create/', CreateProductView.as_view(), name='addproduct'),
    path('product/<int:pk>/update/', UpdateProductView.as_view(), name='updateproduct'),
    path('product/<int:pk>/delete/', DeleteProductView.as_view(), name='deleteproduct'),
    path('search/', searchbar, name='searchbar'),
    path('profile/', Profile, name='profile'),

    path('register/', RegisterView.as_view(), name='register'),
    path('login/', MyLoginView.as_view(), name='login'),
    path('logout/', MyLogoutView.as_view(), name='logout')
]
