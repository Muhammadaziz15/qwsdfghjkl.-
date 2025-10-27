from rest_framework import serializers
from .models import Teacher, Course, Student


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = '__all__'


class CourseSerializer(serializers.ModelSerializer):
    teacher = TeacherSerializer(read_only=True)
    teacher_id = serializers.PrimaryKeyRelatedField(
        queryset=Teacher.objects.all(), source='teacher', write_only=True
    )

    class Meta:
        model = Course
        fields = ['id', 'title', 'description', 'duration', 'price', 'teacher', 'teacher_id']


class StudentSerializer(serializers.ModelSerializer):
    courses = CourseSerializer(many=True, read_only=True)
    course_ids = serializers.PrimaryKeyRelatedField(
        many=True, queryset=Course.objects.all(), source='courses', write_only=True
    )

    class Meta:
        model = Student
        fields = ['id', 'full_name', 'email', 'courses', 'course_ids']
