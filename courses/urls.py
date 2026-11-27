from django.urls import path
from . import views

urlpatterns = [
    path('', views.course_list, name='course_list'),
    path('course/<int:pk>/', views.course_detail, name='course_detail'),
    path('course/<int:pk>/pay/', views.process_payment, name='process_payment'),
    path('course/<int:pk>/payment-success/', views.payment_success, name='payment_success'), # <-- ДОБАВИТЬ
    path('my-courses/', views.my_courses, name='my_courses'),
]