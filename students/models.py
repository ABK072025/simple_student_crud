from django.db import models

# This class represents a table in the database
class Student(models.Model):
    # These are the columns in our table
    roll_no = models.IntegerField()  # Integer field for roll number
    name = models.CharField(max_length=100)  # Text field for name
    student_class = models.CharField(max_length=10)  # Text field for class
    
    # This is what shows when we print a student
    def __str__(self):
        return f"{self.name} (Roll: {self.roll_no})"