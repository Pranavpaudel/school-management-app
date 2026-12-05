from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import (
    # Auth
    student_register,
    teacher_register,
    login_view,
    logout_view,
    # Students
    student_list,
    student_me,
    student_detail,
    # Teachers
    teacher_list,
    teacher_me,
    teacher_detail,
)

app_name = 'studentApp'

urlpatterns = [
    # ------------------------------------------------------------------ Auth
    path('auth/register/student/', student_register,          name='student-register'),
    path('auth/register/teacher/', teacher_register,          name='teacher-register'),
    path('auth/login/',            login_view,                name='login'),
    path('auth/logout/',           logout_view,               name='logout'),
    path('auth/token/refresh/',    TokenRefreshView.as_view(), name='token-refresh'),

    # -------------------------------------------------------------- Students
    path('students/',              student_list,   name='student-list'),
    path('students/me/',           student_me,     name='student-me'),
    path('students/<int:pk>/',     student_detail, name='student-detail'),

    # -------------------------------------------------------------- Teachers
    path('teachers/',              teacher_list,   name='teacher-list'),
    path('teachers/me/',           teacher_me,     name='teacher-me'),
    path('teachers/<int:pk>/',     teacher_detail, name='teacher-detail'),
]
