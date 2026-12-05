from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken

from .models import Student, Teacher
from .serializers import (
    StudentRegisterSerializer,
    TeacherRegisterSerializer,
    LoginSerializer,
    StudentProfileSerializer,
    StudentListSerializer,
    TeacherProfileSerializer,
    TeacherListSerializer,
    get_tokens_for_user,
)


# ---------------------------------------------------------------------------
# Auth
# ---------------------------------------------------------------------------

@api_view(['POST'])
@permission_classes([AllowAny])
def student_register(request):
    """POST /api/auth/register/student/"""
    serializer = StudentRegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()
    tokens = get_tokens_for_user(user)
    return Response(
        {
            'message': 'Student registered successfully.',
            'user': {
                'id':         user.id,
                'email':      user.email,
                'first_name': user.first_name,
                'last_name':  user.last_name,
                'role':       user.role,
            },
            **tokens,
        },
        status=status.HTTP_201_CREATED,
    )


@api_view(['POST'])
@permission_classes([AllowAny])
def teacher_register(request):
    """POST /api/auth/register/teacher/"""
    serializer = TeacherRegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.save()
    tokens = get_tokens_for_user(user)
    return Response(
        {
            'message': 'Teacher registered successfully.',
            'user': {
                'id':         user.id,
                'email':      user.email,
                'first_name': user.first_name,
                'last_name':  user.last_name,
                'role':       user.role,
            },
            **tokens,
        },
        status=status.HTTP_201_CREATED,
    )


@api_view(['POST'])
@permission_classes([AllowAny])
def login_view(request):
    """POST /api/auth/login/"""
    serializer = LoginSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    user = serializer.validated_data['user']
    tokens = get_tokens_for_user(user)
    return Response(
        {
            'message': 'Login successful.',
            'user': {
                'id':         user.id,
                'email':      user.email,
                'first_name': user.first_name,
                'last_name':  user.last_name,
                'role':       user.role,
            },
            **tokens,
        },
        status=status.HTTP_200_OK,
    )


@api_view(['POST'])
@permission_classes([IsAuthenticated])
def logout_view(request):
    """POST /api/auth/logout/  — blacklists the refresh token"""
    refresh_token = request.data.get('refresh')
    if not refresh_token:
        return Response({'error': 'Refresh token is required.'}, status=status.HTTP_400_BAD_REQUEST)
    try:
        token = RefreshToken(refresh_token)
        token.blacklist()
        return Response({'message': 'Logged out successfully.'}, status=status.HTTP_200_OK)
    except Exception:
        return Response({'error': 'Invalid token.'}, status=status.HTTP_400_BAD_REQUEST)


# ---------------------------------------------------------------------------
# Students
# ---------------------------------------------------------------------------

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def student_list(request):
    """GET /api/students/"""
    students = Student.objects.select_related('user').all()
    serializer = StudentListSerializer(students, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET', 'PATCH'])
@permission_classes([IsAuthenticated])
def student_me(request):
    """
    GET   /api/students/me/  — own profile
    PATCH /api/students/me/  — update own profile
    """
    try:
        profile = request.user.student_profile
    except Student.DoesNotExist:
        return Response({'error': 'No student profile for this user.'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = StudentProfileSerializer(profile)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # PATCH
    serializer = StudentProfileSerializer(profile, data=request.data, partial=True)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def student_detail(request, pk):
    """
    GET    /api/students/<pk>/
    PUT    /api/students/<pk>/
    PATCH  /api/students/<pk>/
    DELETE /api/students/<pk>/
    """
    try:
        student = Student.objects.select_related('user').get(pk=pk)
    except Student.DoesNotExist:
        return Response({'error': 'Student not found.'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = StudentProfileSerializer(student)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method in ['PUT', 'PATCH']:
        partial = request.method == 'PATCH'
        serializer = StudentProfileSerializer(student, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    # DELETE
    student.user.delete()  # cascades to student profile
    return Response({'message': 'Student deleted successfully.'}, status=status.HTTP_204_NO_CONTENT)


# ---------------------------------------------------------------------------
# Teachers
# ---------------------------------------------------------------------------

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def teacher_list(request):
    """GET /api/teachers/"""
    teachers = Teacher.objects.select_related('user').all()
    serializer = TeacherListSerializer(teachers, many=True)
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET', 'PATCH'])
@permission_classes([IsAuthenticated])
def teacher_me(request):
    """
    GET   /api/teachers/me/  — own profile
    PATCH /api/teachers/me/  — update own profile
    """
    try:
        profile = request.user.teacher_profile
    except Teacher.DoesNotExist:
        return Response({'error': 'No teacher profile for this user.'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = TeacherProfileSerializer(profile)
        return Response(serializer.data, status=status.HTTP_200_OK)

    # PATCH
    serializer = TeacherProfileSerializer(profile, data=request.data, partial=True)
    serializer.is_valid(raise_exception=True)
    serializer.save()
    return Response(serializer.data, status=status.HTTP_200_OK)


@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
@permission_classes([IsAuthenticated])
def teacher_detail(request, pk):
    """
    GET    /api/teachers/<pk>/
    PUT    /api/teachers/<pk>/
    PATCH  /api/teachers/<pk>/
    DELETE /api/teachers/<pk>/
    """
    try:
        teacher = Teacher.objects.select_related('user').get(pk=pk)
    except Teacher.DoesNotExist:
        return Response({'error': 'Teacher not found.'}, status=status.HTTP_404_NOT_FOUND)

    if request.method == 'GET':
        serializer = TeacherProfileSerializer(teacher)
        return Response(serializer.data, status=status.HTTP_200_OK)

    if request.method in ['PUT', 'PATCH']:
        partial = request.method == 'PATCH'
        serializer = TeacherProfileSerializer(teacher, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data, status=status.HTTP_200_OK)

    # DELETE
    teacher.user.delete()  # cascades to teacher profile
    return Response({'message': 'Teacher deleted successfully.'}, status=status.HTTP_204_NO_CONTENT)
