from django.contrib import admin
from .models import Student

# Register your models here
@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    # What columns to show in the list
    list_display = ('roll_no', 'name', 'student_class')
    
    # Add search functionality
    search_fields = ('name', 'roll_no')
    
    # Add filters on the right side
    list_filter = ('student_class',)
    
    # Order students by roll number
    ordering = ('roll_no',)