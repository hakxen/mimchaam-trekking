from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('region/', views.region_list, name='region_list'),
    path('region/<int:region_id>/', views.region_detail, name='region_detail'),
    path('trek/<int:trek_id>/', views.trek_detail, name='trek_detail'),
    path('gallery/', views.gallery, name='gallery'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
]
