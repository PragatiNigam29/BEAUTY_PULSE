from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("brands/", views.brands, name="brands"),
    path("brands/<int:brand_id>/", views.brand_detail, name="brand_detail"),
    path("products/<int:product_id>/", views.product_detail, name="product_detail"),
    path("products/", views.products, name="products"),
    path("insights/", views.insights, name="insights"),
]