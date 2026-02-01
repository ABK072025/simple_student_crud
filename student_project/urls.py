from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),  # Django admin (built-in)
    path('', include('students.urls')),  # Include our app's URLs
]