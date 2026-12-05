from django.contrib.auth import authenticate
from rest_framework import serializers
from rest_framework_simplejwt.tokens import RefreshToken

from .models import User, Student, Teacher


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def get_tokens_for_user(user):
    refresh = RefreshToken.for_user(user)
    return {
        'refresh': str(refresh),
        'access':  str(refresh.access_token),
    }


# ---------------------------------------------------------------------------
# User
# ---------------------------------------------------------------------------

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model  = User
        fields = ['id', 'email', 'first_name', 'last_name', 'role', 'is_active', 'created_at']
        read_only_fields = ['id', 'created_at']


# ---------------------------------------------------------------------------
# Student Registration
# ---------------------------------------------------------------------------

class StudentRegisterSerializer(serializers.ModelSerializer):
    password         = serializers.CharField(write_only=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True)
    phone            = serializers.CharField(required=False, allow_blank=True)
    date_of_birth    = serializers.DateField(required=False, allow_null=True)
    address          = serializers.CharField(required=False, allow_blank=True)

    class Meta:
        model  = User
        fields = [
            'email', 'first_name', 'last_name',
            'password', 'confirm_password',
            'phone', 'date_of_birth', 'address',
        ]

    def validate(self, attrs):
        if attrs['password'] != attrs.pop('confirm_password'):
            raise serializers.ValidationError({'password': 'Passwords do not match.'})
        return attrs

    def create(self, validated_data):
        profile_data = {
            'phone':         validated_data.pop('phone', None),
            'date_of_birth': validated_data.pop('date_of_birth', None),
            'address':       validated_data.pop('address', None),
        }
        user = User.objects.create_user(role='student', **validated_data)
        Student.objects.create(user=user, **profile_data)
        return user


# ---------------------------------------------------------------------------
# Teacher Registration
# ---------------------------------------------------------------------------

class TeacherRegisterSerializer(serializers.ModelSerializer):
    password         = serializers.CharField(write_only=True, min_length=8)
    confirm_password = serializers.CharField(write_only=True)
    phone            = serializers.CharField(required=False, allow_blank=True)
    subject          = serializers.CharField(required=False, allow_blank=True)
    bio              = serializers.CharField(required=False, allow_blank=True)

    class Meta:
        model  = User
        fields = [
            'email', 'first_name', 'last_name',
            'password', 'confirm_password',
            'phone', 'subject', 'bio',
        ]

    def validate(self, attrs):
        if attrs['password'] != attrs.pop('confirm_password'):
            raise serializers.ValidationError({'password': 'Passwords do not match.'})
        return attrs

    def create(self, validated_data):
        profile_data = {
            'phone':   validated_data.pop('phone', None),
            'subject': validated_data.pop('subject', None),
            'bio':     validated_data.pop('bio', None),
        }
        user = User.objects.create_user(role='teacher', **validated_data)
        Teacher.objects.create(user=user, **profile_data)
        return user


# ---------------------------------------------------------------------------
# Login
# ---------------------------------------------------------------------------

class LoginSerializer(serializers.Serializer):
    email    = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, attrs):
        user = authenticate(username=attrs['email'], password=attrs['password'])
        if not user:
            raise serializers.ValidationError('Invalid email or password.')
        if not user.is_active:
            raise serializers.ValidationError('This account has been deactivated.')
        attrs['user'] = user
        return attrs


# ---------------------------------------------------------------------------
# Student Profile
# ---------------------------------------------------------------------------

class StudentProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model  = Student
        fields = ['id', 'user', 'phone', 'date_of_birth', 'enrollment_date', 'address', 'created_at']
        read_only_fields = ['id', 'enrollment_date', 'created_at']


class StudentListSerializer(serializers.ModelSerializer):
    email      = serializers.EmailField(source='user.email', read_only=True)
    first_name = serializers.CharField(source='user.first_name', read_only=True)
    last_name  = serializers.CharField(source='user.last_name', read_only=True)
    is_active  = serializers.BooleanField(source='user.is_active', read_only=True)

    class Meta:
        model  = Student
        fields = ['id', 'first_name', 'last_name', 'email', 'is_active', 'enrollment_date']


# ---------------------------------------------------------------------------
# Teacher Profile
# ---------------------------------------------------------------------------

class TeacherProfileSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)

    class Meta:
        model  = Teacher
        fields = ['id', 'user', 'phone', 'subject', 'bio', 'hire_date', 'created_at']
        read_only_fields = ['id', 'hire_date', 'created_at']


class TeacherListSerializer(serializers.ModelSerializer):
    email      = serializers.EmailField(source='user.email', read_only=True)
    first_name = serializers.CharField(source='user.first_name', read_only=True)
    last_name  = serializers.CharField(source='user.last_name', read_only=True)
    is_active  = serializers.BooleanField(source='user.is_active', read_only=True)

    class Meta:
        model  = Teacher
        fields = ['id', 'first_name', 'last_name', 'email', 'subject', 'is_active', 'hire_date']
