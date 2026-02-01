from django.urls import path
from . import views

app_name = 'main'

urlpatterns = [
    path('', views.home, name='home'),
    path('women/', views.women_fashion, name='women_fashion'),
    path('men/', views.men_fashion, name='men_fashion'),
    path('kids/', views.kids_fashion, name='kids_fashion'),
    path('skincare/', views.skincare, name='skincare'),
    path('electronics/', views.electronics, name='electronics'),
    path('home-decoration/', views.home_decoration, name='home_decoration'),
    path('test-csrf/', views.test_csrf, name='test_csrf'),
]
