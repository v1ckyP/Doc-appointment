from django.urls import path
from . import views

app_name = 'doctors'
urlpatterns = [
    path('', views.doctor_list, name='list'),
    path('<int:pk>/', views.doctor_detail, name='detail'),
    path('login/', views.doctor_login, name='doctor_login'),
    path('dashboard/', views.doctor_dashboard, name='dashboard'),
    path('profile/', views.doctor_profile, name='profile'),
]
