from django.urls import path,include
from .views import (CategoryListViews, ProductListViews, ProductCreateViews,
                    ProductDetailViews, ProductUpdateViews, ProductDeleteViews)

urlpatterns = [
    path('category/',CategoryListViews.as_view(),name='category'),
    path('',ProductListViews.as_view(),name='product_list'),
    path('create/',ProductCreateViews.as_view(),name='product_create'),
    path('<int:pk>',ProductDetailViews.as_view(),name='product_detail'),
    path('<int:pk>/update/',ProductUpdateViews.as_view(),name='product_update'),
    path('<int:pk>/delete/',ProductDeleteViews.as_view(),name='product_delete')
]

