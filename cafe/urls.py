from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('menu/', views.menu, name='menu'),
    path('preorder/', views.preorder, name='preorder'),
    path('contacts/', views.contacts, name='contacts'),
]