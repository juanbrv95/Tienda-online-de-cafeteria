from django.urls import path
from . import views

urlpatterns = [
    path('', views.ProductListView.as_view(), name='list_product'),
    path('add/', views.ProductFormView.as_view(), name='add_product'),
    path('<slug:slug>/', views.ProductDetailView.as_view(), name='product_detail'),
]
