"""
URL configuration for products_api project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from products.views import ProductDetailMixinView, ProductMixinView

urlpatterns = [
    path('admin/', admin.site.urls),
    # These URLs currently use the explicit GenericAPIView + mixin version.
    path('products/', ProductMixinView.as_view(), name='product-list'),
    path('products/<int:pk>/', ProductDetailMixinView.as_view(), name='product-detail'),

    # To compare the shorter equivalent, import ProductList and ProductDetail
    # above and use those two classes in the paths instead.
]
