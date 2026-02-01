from django.shortcuts import render, redirect
from .models import Student  # Import our Student model

# View for home page - shows all students
def home(request):
    all_students = Student.objects.all()              # Get all students from database
    
    return render(request, 'students/home.html', {    # Send students to template
        'students': all_students
    })

def add_student(request):                             # View to add new student
    if request.method == 'POST':                      # If form is submitted
        # Get data from form
        roll_no = request.POST['roll_no']
        name = request.POST['name']
        student_class = request.POST['student_class']
        
        # Create new student in database
        Student.objects.create(
            roll_no=roll_no,
            name=name,
            student_class=student_class
        )
        
        # Go back to home page
        return redirect('home')
    
    # If GET request, show the form
    return render(request, 'students/add.html')

def edit_student(request, student_id):                # View to edit student
    student = Student.objects.get(id=student_id)      # Get the student we want to edit
    
    if request.method == 'POST':                        # If form is submitted
        # Update student data
        student.roll_no = request.POST['roll_no']
        student.name = request.POST['name']
        student.student_class = request.POST['student_class']
        student.save()  # Save changes to database
        
        # Go back to home page
        return redirect('home')
    
    # If GET request, show form with current data
    return render(request, 'students/edit.html', {
        'student': student
    })

                                                        
def delete_student(request, student_id):                # View to delete student
    student = Student.objects.get(id=student_id)        # Get the student
    
    if request.method == 'POST':  # If confirmation is submitted
        student.delete()  # Delete from database
        return redirect('home')
    
    # If GET request, show confirmation page
    return render(request, 'students/delete.html', {
        'student': student
    })

# Add this function at the end of views.py
def admin_dashboard(request):
    all_students = Student.objects.all()              # Get all students This work like select * from Student
    
    total = Student.objects.count()                   # Count total students
    
    class_count = {}                                   # Count students by class
    for student in all_students:
        if student.student_class in class_count:
            class_count[student.student_class] += 1
        else:
            class_count[student.student_class] = 1
    
    return render(request, 'students/admin.html', {     # Send data to template
        'students': all_students,
        'total_students': total,
        'class_count': class_count
    })