from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from .models import Student
from .forms import StudentForm, StudentSearchForm


def student_list(request):
    """Display all students."""
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {'students': students})


def student_add(request):
    """Add a new student."""
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully!')
            return redirect('student_list')
    else:
        form = StudentForm()

    return render(request, 'students/student_add.html', {'form': form})


def student_detail(request, pk):
    """View student details."""
    student = get_object_or_404(Student, pk=pk)
    return render(request, 'students/student_detail.html', {'student': student})


def student_update(request, pk):
    """Update student information."""
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student updated successfully!')
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)

    return render(request, 'students/student_update.html', {
        'form': form,
        'student': student
    })


def student_delete(request, pk):
    """Delete a student."""
    student = get_object_or_404(Student, pk=pk)

    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Student deleted successfully!')
        return redirect('student_list')

    return render(request, 'students/student_detail.html', {
        'student': student,
        'confirm_delete': True
    })


def student_search(request):
    """Search students."""
    form = StudentSearchForm(request.GET)
    students = Student.objects.none()

    if form.is_valid():
        query = form.cleaned_data.get('query', '')
        if query:
            students = Student.objects.filter(
                Q(name__icontains=query) |
                Q(student_id__icontains=query) |
                Q(course__icontains=query)
            )

    return render(request, 'students/student_search.html', {
        'form': form,
        'students': students
    })
