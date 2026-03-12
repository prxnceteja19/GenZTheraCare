from django.urls import path
from . import views

urlpatterns = [
    path('', views.counselor_list, name='counselor_list'),
    path('counselor/<int:counselor_id>/', views.counselor_detail, name='counselor_detail'),
    path('book/', views.book_appointment, name='book_appointment'),
    path('book/<int:counselor_id>/', views.book_appointment, name='book_appointment_with'),
    path('my-appointments/', views.my_appointments, name='my_appointments'),
    path('cancel/<int:appointment_id>/', views.cancel_appointment, name='cancel_appointment'),
    path("delete/<int:appointment_id>/", views.delete_appointment, name="delete_appointment"),
    path('dashboard/', views.counselor_dashboard, name='counselor_dashboard'),
]
