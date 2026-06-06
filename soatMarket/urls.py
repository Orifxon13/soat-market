from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [

    # 🏠 HOME
    path('', views.home, name='home'),

    # 🔎 DETAIL
    path('watch/<int:id>/', views.watch_detail, name='detail'),

    # ❤️ LIKE
    path('like/<int:id>/', views.like_watch, name='like'),

    # 🛒 CART
    path('add-to-cart/<int:id>/', views.add_to_cart, name='add_to_cart'),
    path('cart/', views.cart, name='cart'),
    path('remove-from-cart/<int:id>/', views.remove_from_cart, name='remove_from_cart'),

    # 💳 CHECKOUT
    path('checkout/<int:id>/', views.checkout, name='checkout'),

    # 🔐 LOGIN / LOGOUT
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
]