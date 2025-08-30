from django.urls import path
from . import views

app_name = "products"

urlpatterns = [
    path('', views.home, name='home'),  # /products/
    path('<int:pk>/', views.product_detail, name='product_detail'),  # /products/<pk>/
    path('categories/', views.category_list, name='category_list'),  # /products/categories/
    path('categories/<int:category_id>/', views.category_products, name='category_products'),  # /products/categories/<id>/
    path('search/', views.product_search, name='product_search'),  # /products/search/
    path('all/', views.product_list, name='product_list'),  # /products/all/

]
