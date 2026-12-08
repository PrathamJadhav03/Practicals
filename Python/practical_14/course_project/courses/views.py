from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Course, Enrollment
from .forms import CourseForm, RegisterForm


def register_view(request):
    """Register a new student user."""
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Registration successful!')
            return redirect('home')
    else:
        form = RegisterForm()

    return render(request, 'courses/register.html', {'form': form})


def _handle_portal_login(request, portal_role):
    """Shared helper for student and administrator login portals."""
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        password = request.POST.get('password', '')
        user = authenticate(request, username=username, password=password)

        if user is None:
            messages.error(request, 'Invalid username or password.')
        elif portal_role == 'admin' and not user.is_staff:
            messages.error(request, 'Access denied. This portal is for Administrators only.')
        elif portal_role == 'student' and user.is_staff:
            messages.error(request, 'Administrators must log in through the Administrator Login portal.')
        else:
            login(request, user)
            messages.success(request, f'Welcome, {user.username}!')
            return redirect('home')

    return render(request, 'courses/login.html', {'portal_role': portal_role})


def login_view(request):
    """Default login route defaults to Student Login portal."""
    return _handle_portal_login(request, 'student')


def student_login_view(request):
    """Dedicated Student Login portal."""
    return _handle_portal_login(request, 'student')


def admin_login_view(request):
    """Dedicated Administrator Login portal."""
    return _handle_portal_login(request, 'admin')


def logout_view(request):
    """Logout current user."""
    logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('student_login')


@login_required
def home(request):
    """Home page - different views for admin and students."""
    courses = Course.objects.all()
    is_admin = request.user.is_staff
    enrolled_course_ids = set()

    if not is_admin:
        enrolled_course_ids = set(
            Enrollment.objects.filter(student=request.user).values_list('course_id', flat=True)
        )

    return render(request, 'courses/home.html', {
        'courses': courses,
        'is_admin': is_admin,
        'enrolled_course_ids': enrolled_course_ids,
    })


# --------------------------------------------------
# Admin-only views
# --------------------------------------------------

@login_required
def course_create(request):
    """Create a new course (admin only)."""
    if not request.user.is_staff:
        messages.error(request, 'Only administrators can create courses.')
        return redirect('home')

    if request.method == 'POST':
        form = CourseForm(request.POST)
        if form.is_valid():
            course = form.save(commit=False)
            course.created_by = request.user
            course.save()
            messages.success(request, 'Course created successfully!')
            return redirect('home')
    else:
        form = CourseForm()

    return render(request, 'courses/course_form.html', {
        'form': form,
        'title': 'Create Course'
    })


@login_required
def course_update(request, pk):
    """Update a course (admin only)."""
    if not request.user.is_staff:
        messages.error(request, 'Only administrators can update courses.')
        return redirect('home')

    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        form = CourseForm(request.POST, instance=course)
        if form.is_valid():
            form.save()
            messages.success(request, 'Course updated successfully!')
            return redirect('home')
    else:
        form = CourseForm(instance=course)

    return render(request, 'courses/course_form.html', {
        'form': form,
        'title': 'Update Course'
    })


@login_required
def course_delete(request, pk):
    """Delete a course (admin only)."""
    if not request.user.is_staff:
        messages.error(request, 'Only administrators can delete courses.')
        return redirect('home')

    course = get_object_or_404(Course, pk=pk)

    if request.method == 'POST':
        course.delete()
        messages.success(request, 'Course deleted successfully!')
        return redirect('home')

    return render(request, 'courses/course_confirm_delete.html', {
        'course': course
    })


# --------------------------------------------------
# Student views
# --------------------------------------------------

@login_required
def course_enroll(request, pk):
    """Enroll in a course (student only)."""
    if request.user.is_staff:
        messages.info(request, 'Administrators cannot enroll in courses.')
        return redirect('home')

    if request.method != 'POST':
        return redirect('home')

    course = get_object_or_404(Course, pk=pk)

    if course.is_full():
        messages.error(request, 'This course is full.')
        return redirect('home')

    enrollment, created = Enrollment.objects.get_or_create(
        student=request.user,
        course=course
    )

    if created:
        messages.success(request, f'Successfully enrolled in {course.title}!')
    else:
        messages.info(request, 'You are already enrolled in this course.')

    return redirect('my_courses')


@login_required
def my_courses(request):
    """View enrolled courses (student only)."""
    if request.user.is_staff:
        messages.info(request, 'Administrators manage courses from the Home dashboard.')
        return redirect('home')

    enrollments = Enrollment.objects.select_related('course').filter(student=request.user)

    return render(request, 'courses/my_courses.html', {
        'enrollments': enrollments
    })
