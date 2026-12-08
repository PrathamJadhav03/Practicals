from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('login/student/', views.student_login_view, name='student_login'),
    path('login/admin/', views.admin_login_view, name='admin_login'),
    path('logout/', views.logout_view, name='logout'),
    path('course/create/', views.course_create, name='course_create'),
    path('course/<int:pk>/update/', views.course_update, name='course_update'),
    path('course/<int:pk>/delete/', views.course_delete, name='course_delete'),
    path('course/<int:pk>/enroll/', views.course_enroll, name='course_enroll'),
    path('my-courses/', views.my_courses, name='my_courses'),
]
