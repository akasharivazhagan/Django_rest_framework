from django.contrib import admin
from django.urls import path
from student.views import *
from student.views import teacher_api, teacher_api_by_id

urlpatterns = [
    
    path('details/', studentApI.as_view()),
    path('details/<int:student_id>/', studentApI.as_view()),
    
    path('teacher/', teacherApI.as_view()),
    path('teacher/<int:teacher_id>/', teacherApI.as_view()),
    
    path('ranksheet/', ranksheetApI.as_view()),
    path('ranksheet/<int:id>/', ranksheetApI.as_view()),
    
    path('teacher_api/', teacher_api),
    path('teacher_api/<int:teacher_id>/', teacher_api_by_id),
]

