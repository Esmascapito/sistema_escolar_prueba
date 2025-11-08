from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="index"),
    path('acercade/', views.acercade, name='acercade'), 
    path('mision/', views.misionvision, name="misionvision"),
    path('contactanos/', views.contactanos, name="contactanos"),
    path('iniciarsesion/', views.iniciarsesion, name="iniciarsesion"),
]