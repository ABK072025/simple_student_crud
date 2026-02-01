from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add/', views.add_student, name='add'),
    path('edit/<int:student_id>/', views.edit_student, name='edit'),
    path('delete/<int:student_id>/', views.delete_student, name='delete'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),  # ADD THIS LINE
]