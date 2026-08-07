from django.urls import path
from . import views

urlpatterns = [
    path('', views.pendaftaran_view, name='pendaftaran'),
    path('sukses/', views.sukses_view, name='pendaftaran_sukses'),
    path('rekap/', views.rekap_view, name='pendaftaran_rekap'),
]